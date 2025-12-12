"""
PDF 处理和 VLM OCR 逻辑
"""
import base64
from openai import OpenAI


def encode_image_to_base64(image_bytes: bytes) -> str:
    """
    将图片字节编码为 Base64 字符串
    
    Args:
        image_bytes: 图片字节数据
        
    Returns:
        Base64 编码的字符串
    """
    return base64.b64encode(image_bytes).decode('utf-8')


def call_vlm_api(
    image_base64: str,
    prompt: str,
    api_key: str,
    base_url: str,
    model_name: str,
    timeout: int = 120,
    context: str = ""
) -> str:
    """
    使用 OpenAI 库调用 VLM 模型进行 OCR
    
    Args:
        image_base64: Base64 编码的图片
        prompt: 提示词
        api_key: API 密钥
        base_url: API 基础 URL
        model_name: 模型名称
        timeout: 请求超时时间（秒）
        context: 前面页面的内容作为上下文（可选）
        
    Returns:
        VLM 返回的文本内容
        
    Raises:
        RuntimeError: 如果 API 调用失败
    """
    # 构建带上下文的提示词
    if len(context) > 0:
        full_prompt = f"""这是一份pdf扫描的连续页面。以下是前面2页已提取的内容，作为上下文，请保持术语和表述的一致性：
--- 前文内容 ---
{context}
--- 前文结束 ---
现在请处理当前页面，以下是单页内容提取的任务要求：
{prompt}"""
    else:
        full_prompt = prompt
    
    try:
        # 初始化 OpenAI 客户端
        client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout
        )
        
        # 创建聊天完成请求
        completion = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_base64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": full_prompt
                        }
                    ]
                }
            ]
        )
        
        # 提取返回的文本内容
        if completion.choices and len(completion.choices) > 0:
            content = completion.choices[0].message.content
            return content if content else ""
        else:
            raise RuntimeError("Unexpected API response: no choices returned")
            
    except Exception as e:
        raise RuntimeError(f"VLM API call failed: {str(e)}")
