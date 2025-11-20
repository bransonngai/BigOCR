# BigOCR - PDF OCR Processing Tool

A user-friendly desktop application built with PySide6 that streamlines PDF optical character recognition (OCR) processing through an intuitive drag-and-drop interface.

![Application Screenshot](capture.png)

## Overview

BigOCR provides a simple graphical interface for processing PDF documents with OCRmyPDF. The application allows users to easily convert scanned PDFs or image-based PDFs into searchable, text-selectable documents without needing to use command-line tools.

## Features

- **Drag & Drop Interface**: Simply drag PDF files into the application window for instant processing
- **Browse Functionality**: Alternative file selection through a standard file dialog
- **Async Processing**: Multi-threaded background processing keeps the UI responsive during OCR operations
- **Real-time Logging**: Live status updates and processing logs with color-coded messages
- **Automatic File Naming**: Processed files are automatically saved with `_readable.pdf` suffix
- **Visual Feedback**: Interactive UI elements provide clear visual cues during drag-and-drop operations

## Technology Stack

- **Python 3.x**
- **PySide6**: Qt6-based GUI framework for cross-platform desktop applications
- **OCRmyPDF**: Backend OCR engine for PDF processing
- **Threading**: QThread for non-blocking background operations

## Prerequisites

Before running BigOCR, ensure you have the following installed:

1. **Python 3.7+**
2. **OCRmyPDF** and its dependencies:
   ```bash
   # macOS
   brew install ocrmypdf
   
   # Linux (Ubuntu/Debian)
   sudo apt-get install ocrmypdf
   
   # Windows (requires Tesseract OCR)
   pip install ocrmypdf
   ```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/bransonngai/BigOCR.git
   cd BigOCR
   ```

2. Install Python dependencies:
   ```bash
   pip install PySide6
   ```

## Usage

1. Launch the application:
   ```bash
   python ocr_gui.py
   ```

2. Process PDFs using either method:
   - **Drag & Drop**: Drag PDF files from your file explorer directly into the application window
   - **Browse**: Click the "Browse for PDF..." button to select files through a dialog

3. Monitor the processing log for status updates:
   - ✓ Green messages indicate successful processing
   - ✗ Red messages indicate errors
   - Black messages show general status information

4. Find your processed files in the same directory as the original, with `_readable.pdf` appended to the filename

## How It Works

The application uses OCRmyPDF with the following command configuration:
```bash
ocrmypdf --output-type pdf --redo-ocr [input.pdf] [output_readable.pdf]
```

- `--output-type pdf`: Ensures output is in PDF format
- `--redo-ocr`: Forces re-processing of PDFs that may already contain OCR text

## Project Structure

```
BigOCR/
├── ocr_gui.py      # Main application file with GUI and OCR logic
├── README.md       # Project documentation
└── capture.png     # Application screenshot
```

## Code Architecture

- **OCRWorker**: QThread subclass that handles OCR processing in the background
- **DropArea**: Custom QLabel widget with drag-and-drop support and visual feedback
- **OCRApp**: Main application window managing UI components and workflow

## Future Enhancements

- Batch processing queue with progress tracking
- Configurable OCR settings (language, DPI, optimization level)
- PDF preview before/after processing
- Custom output directory selection
- Processing history and statistics

## License

This project is available as a portfolio demonstration piece.

## Acknowledgments

- Built with [PySide6](https://doc.qt.io/qtforpython/) for modern Qt6 GUI development
- Powered by [OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) for reliable OCR processing
