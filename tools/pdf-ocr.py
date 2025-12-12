from collections.abc import Generator
from typing import Any
import fitz  # PyMuPDF
import io
import os
import logging
import requests

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin.file.file import File
from dify_plugin.config.logger_format import plugin_logger_handler
from pydantic import BaseModel

from utils.pdf_processor import encode_image_to_base64, call_vlm_api

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(plugin_logger_handler)


class ToolParameters(BaseModel):
    pdf_files: list[File]
    api_key: str
    base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    model_name: str = "qwen3-vl-plus"
    prompt: str = "请按阅读顺序从此图像中提取所有文本内容。保持原始格式和结构。"
    dpi: int = 150
    context_page_num: int = 2


class PdfOcrTool(Tool):
    def _open_pdf_from_file(self, file: File):
        """
        基于官方插件模式的健壮文件处理
        优先级: bytes > str (path) > file.url (HTTP)
        """
        logger.info(f"Processing file: {file.filename}")
        
        try:
            # 模式1: file.blob 是 bytes（最常见）
            if isinstance(file.blob, bytes):
                logger.info(f"Processing as binary data ({len(file.blob)} bytes)")
                file_bytes = io.BytesIO(file.blob)
                return fitz.open(stream=file_bytes, filetype="pdf")
            
            # 模式2: file.blob 是 str（文件路径）
            elif isinstance(file.blob, str):
                logger.info(f"Processing as file path: {file.blob[:100]}...")
                try:
                    # 直接作为文件路径访问
                    return fitz.open(file.blob)
                except Exception as path_error:
                    logger.warning(f"File path access failed: {path_error}")
                    raise path_error
            
            # 模式3: 其他类型
            else:
                logger.warning(f"Unsupported blob type: {type(file.blob)}")
                raise ValueError(f"Unsupported file.blob type: {type(file.blob)}")
                
        except Exception as blob_error:
            # file.blob 处理失败，回退到 file.url
            if hasattr(file, 'url') and file.url:
                logger.info(f"Fallback to file.url: {file.url}")
                
                # 修复 Docker 内部网络 URL
                modified_url = self._fix_docker_url(file.url)
                logger.info(f"Modified URL for Docker network: {modified_url}")
                
                try:
                    response = requests.get(modified_url, timeout=30)
                    response.raise_for_status()
                    logger.info(f"Downloaded {len(response.content)} bytes from URL")
                    file_bytes = io.BytesIO(response.content)
                    return fitz.open(stream=file_bytes, filetype="pdf")
                except Exception as url_error:
                    logger.error(f"URL download failed: {url_error}")
                    raise Exception(f"File processing failed: blob error({blob_error}), URL error({url_error})")
            else:
                logger.error(f"No file.url available, blob error: {blob_error}")
                raise Exception(f"Cannot access file: {blob_error}")
    
    def _get_docker_hosts(self):
        """
        Docker Compose 服务名优先级列表
        基于实际容器配置
        """
        return [
            'nginx',        # docker-nginx-1 (Port 80)
            'api',          # docker-api-1 (Port 5001)  
            'web',          # docker-web-1 (Port 3000)
            'dify-api',     # 备用名
            'dify-web',     # 备用名
        ]
    
    def _fix_docker_url(self, url: str) -> str:
        """
        修复 Docker 容器网络中的 URL
        将相对路径或不完整 URL 转换为完整 URL（多主机回退）
        """
        # 首先尝试从环境变量获取 Dify 服务地址
        dify_host = self._get_dify_host_from_env()
        
        # 相对路径（/files/...）的情况，尝试多个主机
        if url.startswith('/'):
            hosts_to_try = []
            
            # 优先使用环境变量中的地址
            if dify_host:
                hosts_to_try.append(dify_host)
            
            # 然后尝试其他常见地址
            hosts_to_try.extend([
                'http://localhost',
                'http://127.0.0.1', 
                'http://nginx',
                'http://web',
                'http://api',
                'http://dify-web',
                'http://dify-api'
            ])
            
            for host in hosts_to_try:
                try:
                    test_url = f"{host}{url}"
                    # 短超时测试
                    response = requests.head(test_url, timeout=3)
                    if response.status_code < 500:  # 4xx 错误也表示文件服务器有响应
                        logger.info(f"Docker URL fix successful: {url} -> {test_url}")
                        return test_url
                except Exception as e:
                    logger.debug(f"Host {host} failed: {e}")
                    continue
            
            # 所有尝试失败，使用环境变量中的地址或 localhost 作为默认
            fallback_host = dify_host if dify_host else "http://localhost"
            fallback_url = f"{fallback_host}{url}"
            logger.warning(f"All Docker hosts failed, using fallback: {url} -> {fallback_url}")
            return fallback_url
        
        # 包含 localhost 的情况
        if 'localhost' in url:
            modified_url = url.replace('localhost', 'nginx')
            logger.info(f"Docker URL fix: {url} -> {modified_url}")
            return modified_url
        
        return url
    
    def _get_dify_host_from_env(self) -> str:
        """
        从环境变量获取 Dify 服务地址
        """
        # 尝试从多个环境变量获取
        for key in ("FILES_URL", "DIFY_URL", "INTERNAL_FILES_URL"):
            value = os.environ.get(key)
            if value and (value.startswith("http://") or value.startswith("https://")):
                logger.info(f"Found Dify host from {key}: {value}")
                return value.rstrip("/")
        
        # 尝试从 REMOTE_INSTALL_URL 推断
        remote_url = os.environ.get("REMOTE_INSTALL_URL", "")
        if remote_url:
            # 移除端口号（如果有）
            if ":" in remote_url:
                host = remote_url.split(":")[0]
            else:
                host = remote_url
            
            # 构建 http URL
            if host and host not in ("localhost", "127.0.0.1"):
                result = f"http://{host}"
                logger.info(f"Inferred Dify host from REMOTE_INSTALL_URL: {result}")
                return result
        
        return ""
    
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        """
        将 PDF 文件转换为图像并使用 VLM 模型进行 OCR
        
        Args:
            tool_parameters: 工具输入参数字典:
                - pdf_files (Array[File]): 要处理的 PDF 文件列表
                - api_key (str): VLM API 密钥
                - base_url (str): VLM API 基础 URL
                - model_name (str): VLM 模型名称
                - prompt (str): OCR 提示词
                - dpi (int): 图像分辨率（默认: 150）
        
        Yields:
            ToolInvokeMessage: 包含 OCR 提取文本的消息
        """
        
        # 输入参数调试输出
        logger.info(f"Tool parameters: {list(tool_parameters.keys())}")
        
        pdf_files = tool_parameters.get("pdf_files")
        if pdf_files is None:
            logger.warning("No pdf_files parameter provided")
            yield self.create_text_message("Error: No PDF files provided.")
            return
        
        logger.info(f"Received {len(pdf_files)} files")
        for i, file in enumerate(pdf_files):
            logger.info(f"File {i+1}: {file.filename} ({file.mime_type}, {file.size} bytes)")
            if hasattr(file, 'url'):
                logger.info(f"  URL: {file.url}")

            
        try:
            params = ToolParameters(**tool_parameters)
        except Exception as e:
            yield self.create_text_message(f"Parameter error: {str(e)}")
            return
        
        pdf_files = params.pdf_files
        api_key = params.api_key
        base_url = params.base_url
        model_name = params.model_name
        prompt = params.prompt
        dpi = params.dpi
        context_page_num = params.context_page_num
        
        if not pdf_files:
            yield self.create_text_message("Error: No PDF files provided.")
            return
        
        total_pages = 0
        
        for file_index, pdf_file in enumerate(pdf_files):
            try:
                logger.info(f"Processing PDF file: {pdf_file.filename}")
                
                # 基于官方模式的文件处理
                pdf_document = self._open_pdf_from_file(pdf_file)
                file_pages = len(pdf_document)
                total_pages += file_pages
                
                yield self.create_text_message(f"PDF {file_index + 1}/{len(pdf_files)}: {pdf_file.filename} - {file_pages} pages")
                
                # 存储当前文件的页面结果（用于上下文）
                page_results = []
                
                # 将每页转换为图像并进行 OCR
                for page_num in range(file_pages):
                    page = pdf_document[page_num]
                    
                    # 将页面转换为图像（指定 DPI）
                    mat = fitz.Matrix(dpi/72, dpi/72)  # 72 DPI 是默认值
                    pix = page.get_pixmap(matrix=mat)
                    
                    # 将图像数据转换为字节数组
                    img_data = pix.tobytes("png")
                    
                    # 编码为 Base64
                    image_base64 = encode_image_to_base64(img_data)
                    
                    # 构建上下文（使用前面 context_page_num 页的内容）
                    context = ""
                    if page_results:
                        recent_pages = page_results[-context_page_num:]
                        context_parts = []
                        for prev_page_num, prev_text in recent_pages:
                            context_parts.append(f"[Page {prev_page_num}]\n{prev_text}")
                        context = "\n\n".join(context_parts)
                    
                    try:
                        # 调用 VLM API 进行 OCR
                        logger.info(f"Processing OCR for page {page_num + 1}/{file_pages}...")
                        ocr_text = call_vlm_api(
                            image_base64=image_base64,
                            prompt=prompt,
                            api_key=api_key,
                            base_url=base_url,
                            model_name=model_name,
                            timeout=120,
                            context=context
                        )
                        
                        # 保存结果
                        page_results.append((page_num + 1, ocr_text))
                        
                        # 实时输出每页结果
                        yield self.create_text_message(f"\n--- Page {page_num + 1}/{file_pages} ---\n{ocr_text}")
                        
                        logger.info(f"Page {page_num + 1} OCR completed")
                        
                    except Exception as ocr_error:
                        error_msg = f"Page {page_num + 1} OCR failed: {str(ocr_error)}"
                        logger.error(error_msg)
                        
                        # 实时输出错误信息
                        yield self.create_text_message(f"--- Page {page_num + 1}/{file_pages} (error) ---\nProcessing failed: {str(ocr_error)}")
                        
                        page_results.append((page_num + 1, f"[Processing failed: {str(ocr_error)}]"))
                
                pdf_document.close()
                
            except Exception as e:
                error_msg = f"Error processing PDF {file_index + 1}: {str(e)}"
                logger.error(error_msg)
                yield self.create_text_message(error_msg)
                continue
        
        if total_pages == 0:
            yield self.create_text_message("No PDF files to process.")
