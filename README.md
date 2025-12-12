# PDF OCR Plugin

## Overview

**PDF OCR** is a comprehensive Dify plugin designed to extract text content from PDF documents through intelligent image conversion and Vision Language Model (VLM) based optical character recognition. This plugin seamlessly converts PDF pages into high-quality images and leverages advanced VLM technology to perform accurate OCR, making it ideal for document digitization, form processing, and automated text extraction workflows.

## Requirements

- **Dify Version**: v1.6.0 or later (required for file input parameter support)
- **VLM API Access**: Valid API credentials for a Vision Language Model service
- **Supported Formats**: PDF files (single or batch processing)

## Features

- **Multi-page PDF Support**: Automatically process entire PDF documents with multiple pages, converting each page to individual images for OCR
- **Batch Processing Capability**: Handle multiple PDF files simultaneously with sequential processing for optimal stability
- **Customizable Resolution**: Flexible DPI settings (72 DPI for web, 150 DPI for standard quality, 300 DPI for high-quality output)
- **Multiple Output Formats**: Support for both PNG (lossless quality) and JPEG (compressed format) image outputs
- **VLM-Optimized Output**: Generated images are specifically optimized for Vision Language Model processing and analysis
- **Multi-language Support**: Full support for English, Japanese, Simplified Chinese, and Portuguese text extraction
- **Flexible File Input**: Compatible with multiple file input methods including direct uploads, URLs, and Dify internal storage
- **Context-Aware OCR**: Maintains consistency across pages using configurable context from previous pages
- **Rich Metadata**: Comprehensive output metadata including page information, dimensions, resolution, and processing statistics

## Installation and Setup

### Step 1: Install the Plugin
1. Navigate to the Dify Plugin Marketplace
2. Search for "PDF OCR"
3. Click Install to add the plugin to your Dify instance

### Step 2: Configure VLM API Credentials
1. Obtain API credentials from your chosen VLM provider
2. In the plugin configuration, enter:
   - **API Key**: Your VLM service API key
   - **Base URL**: The API endpoint URL (default: `https://dashscope.aliyuncs.com/compatible-mode/v1`)
   - **Model Name**: The specific VLM model identifier (default: `qwen3-vl-plus`)

### Step 3: Verify Installation
- The plugin is ready for use after configuration
- Test with a sample PDF to ensure proper setup

![Configuration Screenshot](./docs/images/install.png)

## Tool Parameters and Configuration

### Input Parameters

#### File Input
- **PDF Files** (Required): Select one or multiple PDF documents for processing. Supports batch operations for multiple files.

#### API Configuration
- **API Key** (Required): Authentication credential for the VLM service provider
- **Base URL** (Optional): The base endpoint URL for VLM API calls
  - Default: `https://dashscope.aliyuncs.com/compatible-mode/v1`
  - Customize based on your VLM provider's requirements
- **Model Name** (Optional): Specifies which VLM model to use for OCR
  - Default: `qwen3-vl-plus`
  - Refer to your provider's documentation for available models

#### OCR Processing Settings
- **OCR Prompt** (Optional): Custom instruction text to guide the VLM model during text extraction
  - Default: "Extract all text content from this image in reading order. Maintain original formatting and structure."
  - Customize to match your specific OCR requirements
- **DPI (Resolution)** (Optional): Output image resolution in dots per inch
  - Default: 150 DPI
  - Range: 72-300 DPI
  - Higher values produce better OCR accuracy but increase processing time and file size
- **Context Pages** (Optional): Number of previous pages to include as context for improved consistency
  - Default: 2 pages
  - Helps maintain formatting and terminology consistency across multi-page documents

![Parameter Configuration](./docs/images/params.png)

### Advanced File Handling

The plugin intelligently manages various file input methods:
- **Direct Binary Upload**: PDF files uploaded directly are processed in memory without temporary storage
- **Remote File URLs**: Supports HTTP/HTTPS URLs with automatic fallback mechanisms for reliability
- **Dify File Storage**: Seamless integration with Dify's internal file management system

## Usage Guide

### Integration with Dify Workflows

PDF OCR integrates seamlessly with both **Chatflow/Workflow** and **Agent** application types.

#### Chatflow and Workflow Integration

1. **Add the PDF OCR Node**
   - Open your Chatflow or Workflow editor
   - Add the PDF OCR tool node to your pipeline

2. **Configure Input Parameters**
   - Specify the PDF file(s) to process
   - Enter VLM API credentials and configuration
   - Set OCR parameters (DPI, prompt, context pages)

3. **Define Variables and Outputs**
   - Map input variables from previous workflow steps
   - Configure output handling for extracted text
   - Set up error handling and fallback options

4. **Execute and Monitor**
   - Run the workflow to trigger PDF OCR processing
   - Monitor progress for batch operations
   - Retrieve extracted text content from outputs

![Workflow Integration Example](./docs/images/pdf-ocr_workflow_en.png)

## Advanced Features

### Batch Processing
The plugin efficiently handles multiple PDF files in a single operation. Files are processed sequentially to ensure memory stability and consistent performance. Progress information is provided for each file in the batch.

### Dynamic File Input Methods
- **Direct Upload**: Binary PDF data is processed in-memory without creating temporary files
- **URL References**: Remote PDFs are automatically downloaded with retry logic for network reliability
- **Dify Storage Integration**: Direct access to files stored in Dify's file management system

### Comprehensive Output Metadata
Each processed image includes detailed metadata:
- Source PDF filename and page number
- Image dimensions (width and height in pixels)
- Output resolution (DPI)
- File size information
- Processing duration and statistics

## Performance and Specifications

| Aspect | Details | Notes |
|--------|---------|-------|
| **Maximum File Size** | Limited by available system RAM | No artificial file size restrictions |
| **DPI Range** | 72-300 DPI | Higher DPI settings increase output file size |
| **Processing Mode** | Sequential | Ensures stable memory usage and consistent results |
| **Batch Capacity** | Unlimited | Process as many files as system resources allow |
| **Output Formats** | PNG, JPEG | PNG for lossless quality, JPEG for compression |

## Troubleshooting

### File Input Parameter Not Visible
- **Solution**: Update Dify to version 1.6.0 or later
- Ensure the plugin is properly installed and enabled

### OCR Quality Issues
- Increase DPI setting (try 200-300 DPI for scanned documents)
- Verify VLM API credentials are correct
- Check OCR prompt is appropriate for document type

### Performance Optimization
- Reduce DPI for faster processing (72-150 DPI for standard documents)
- Process large batches in smaller groups if memory is limited
- Use JPEG format instead of PNG to reduce file sizes

## Resources

### Documentation
- [Plugin Deployment Guide](PLUGIN_DEPLOYMENT_GUIDE.md) - Detailed setup, deployment, and troubleshooting
- [Privacy Policy](PRIVACY.md) - Data handling and privacy practices
- [Dify Plugin Documentation](https://docs.dify.ai/plugins) - Official Dify plugin development guide

### External Resources
- [PyMuPDF Documentation](https://pymupdf.readthedocs.io/) - PDF processing library reference
- [Dify Community](https://github.com/langgenius/dify) - Official Dify repository and community

## License

This project is licensed under the MIT License. See the LICENSE file for complete details.

## Support and Feedback

For assistance, bug reports, or feature requests:
- **Documentation**: Refer to the [Plugin Deployment Guide](PLUGIN_DEPLOYMENT_GUIDE.md) for comprehensive troubleshooting
- **Community Support**: [Join the Dify Community](https://github.com/langgenius/dify) for plugin-related discussions and support

## Version History

- **v1.1.0**: Added configurable `context_page_num` parameter for improved multi-page consistency
- **v1.0.0**: Initial production release with dynamic file processing, multi-format support, and comprehensive error handling



