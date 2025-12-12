# Privacy Policy for PDF OCR Plugin

**Effective Date:** December 12, 2025  
**Last Updated:** December 12, 2025  

## Overview

This Privacy Policy explains how the PDF OCR Plugin ("the Plugin") handles data during its operation. The Plugin is designed with privacy as a core principle, processing documents locally while utilizing external Vision Language Model (VLM) services for optical character recognition.

## Data Collection and Usage

### Personal Data Collection Statement
**The PDF OCR Plugin does NOT collect, store, or retain any personal data from users.**

The Plugin operates according to the following principles:

1. **Document Processing**: The Plugin processes PDF files provided by users to convert them into images and perform OCR using Vision Language Model technology
2. **No Plugin-Side Storage**: No personal information, document contents, or metadata are stored or retained by the Plugin itself
3. **External VLM API Integration**: Converted images are transmitted to a user-configured VLM API service for OCR processing
4. **Local PDF Conversion**: PDF to image conversion is performed locally within the Dify environment using the PyMuPDF library

### Data Processing Activities

#### Data Processing Scope:
- **PDF Document Content**: Temporary in-memory processing of PDF files to extract individual pages as images
- **Image Generation**: Creation of image files from PDF pages for VLM processing
- **File Metadata**: Basic file information (filename, page count, dimensions) used for processing purposes only
- **Processing Parameters**: Configuration settings provided by the user (DPI, OCR prompt, context pages)

#### Data NOT Collected by the Plugin:
- No personal identifiers (names, email addresses, phone numbers, user IDs)
- No device information (IP addresses, device IDs, MAC addresses, location data)
- No user behavioral data or usage analytics
- No authentication credentials or security tokens
- No financial information, health data, or sensitive personal information
- No tracking cookies or similar monitoring mechanisms

#### Data Retention and Disposal:
- **In-Memory Processing**: All file processing is performed in system memory without creating persistent files
- **No Plugin Storage**: The Plugin does not store, cache, or retain any user documents or generated images
- **Immediate Disposal**: All processed data is immediately discarded from memory after processing completion
- **No Backup Copies**: No backup or archive copies of processed documents are created

### Third-Party Services and Data Sharing

#### PyMuPDF Library
The Plugin utilizes the PyMuPDF library for PDF to image conversion:
- **Local Processing**: PyMuPDF performs all PDF conversion operations locally within the Dify environment
- **No Data Collection**: PyMuPDF does not collect user data or send information to external servers
- **Open Source**: PyMuPDF is an open-source library with transparent code available for review
- **More Information**: [PyMuPDF GitHub Repository](https://github.com/pymupdf/PyMuPDF)

#### Vision Language Model (VLM) API Service
The Plugin transmits converted images to a user-configured external VLM API service for OCR processing:
- **Image Transmission**: Converted PDF images are sent to the VLM API endpoint specified by the user
- **User Control**: Users select and configure their VLM service provider (e.g., Alibaba DashScope, OpenAI, or other providers)
- **Plugin Responsibility**: The Plugin does not control, monitor, or manage data handling on the VLM service side
- **Provider Policies**: Users are responsible for reviewing and accepting the privacy policies of their chosen VLM provider
- **Data Handling**: Users should understand that image data will be processed by the external VLM service according to that provider's terms

### Data Security Measures

- **Local Processing**: PDF to image conversion is performed within the secure Dify platform environment
- **In-Memory Operations**: All processing occurs in system memory without intermediate file storage
- **API Transmission**: Image data is transmitted to the VLM API using standard HTTPS/TLS encryption
- **No Persistent Logs**: The Plugin does not maintain persistent logs of processed documents or extracted text
- **Dify Integration**: Security is maintained through Dify's platform-level security infrastructure

### User Rights and Data Subject Rights

Since the PDF OCR Plugin does not collect or store personal data:
- **Data Access**: No personal data is stored by the Plugin, so data access requests are not applicable
- **Data Deletion**: No deletion requests are necessary as no data is retained
- **Data Portability**: Data portability rights do not apply to Plugin operations
- **Right to Withdraw**: Users can discontinue use of the Plugin at any time

Users retain full rights to their own documents and may delete or modify their PDFs at any time.

### Data Breach and Incident Response

In the unlikely event of a security incident:
- Users should immediately discontinue use of the Plugin
- Contact the Dify platform administrators for assistance
- Review the security incident response procedures in the Dify documentation

### Contact Information

For questions, concerns, or inquiries regarding this Privacy Policy:
- **Developer**: rrfrrf
- **Plugin Support**: Refer to the Plugin Deployment Guide for technical support
- **Dify Community**: [Dify GitHub Community](https://github.com/langgenius/dify)

### Policy Updates and Changes

This Privacy Policy may be updated periodically to reflect changes in the Plugin's functionality or applicable regulations. Users will be notified of significant changes through:
- Updates posted in the plugin's documentation
- Version release notes
- Dify platform notifications

The "Last Updated" date at the top of this policy indicates when the most recent revision was made.

### Regulatory Compliance

This Privacy Policy and the PDF OCR Plugin's data handling practices are designed to comply with:
- **Dify Plugin Privacy Protection Guidelines**: Adherence to Dify's plugin privacy standards and requirements
- **General Data Protection Regulation (GDPR)**: Compliance with EU data protection regulations for users in the European Union
- **California Consumer Privacy Act (CCPA)**: Compliance with California privacy law requirements
- **Other Applicable Laws**: Compliance with applicable data protection and privacy laws in relevant jurisdictions

### Special Considerations

#### For Users in the European Union (GDPR)
- The Plugin does not process personal data as defined by GDPR
- No data processing agreements are required
- Users retain full control over their documents

#### For Users in California (CCPA)
- The Plugin does not collect personal information as defined by CCPA
- No consumer rights disclosures are required
- Users are not subject to data sale restrictions

#### For Users in Other Jurisdictions
- The Plugin's privacy practices are designed to meet or exceed applicable privacy standards
- Users should review local privacy laws relevant to their jurisdiction

---

## Summary

The PDF OCR Plugin is designed with privacy-first principles. The Plugin converts PDF documents to images locally within the Dify environment and sends these images to a user-configured external VLM API for optical character recognition. The Plugin itself does not collect, store, or retain any personal data or document content. Users maintain complete control over their documents and are responsible for understanding the privacy practices of their chosen VLM service provider. For questions about this policy or the Plugin's privacy practices, please contact the developer or consult the Plugin Deployment Guide.