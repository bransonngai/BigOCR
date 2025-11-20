import sys
import os
import subprocess
from pathlib import Path
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QLabel, QTextEdit, QPushButton, QFileDialog)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QDragEnterEvent, QDropEvent


class OCRWorker(QThread):
    """Worker thread to run OCRmyPDF in the background"""
    finished = Signal(str, bool, str)  # filename, success, message
    
    def __init__(self, input_file):
        super().__init__()
        self.input_file = input_file
        
    def run(self):
        try:
            # Generate output filename
            input_path = Path(self.input_file)
            output_file = input_path.parent / f"{input_path.stem}_readable.pdf"
            
            # Run ocrmypdf command
            cmd = [
                'ocrmypdf',
                '--output-type', 'pdf',
                '--redo-ocr',
                str(input_path),
                str(output_file)
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                self.finished.emit(
                    input_path.name,
                    True,
                    f"Successfully processed: {output_file.name}"
                )
            else:
                self.finished.emit(
                    input_path.name,
                    False,
                    f"Error: {result.stderr}"
                )
                
        except Exception as e:
            self.finished.emit(
                self.input_file,
                False,
                f"Exception: {str(e)}"
            )


class DropArea(QLabel):
    """Custom label that accepts drag and drop"""
    file_dropped = Signal(str)
    
    def __init__(self, text):
        super().__init__(text)
        self.setAcceptDrops(True)
        self.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #aaa;
                border-radius: 10px;
                padding: 50px;
                background-color: #f0f0f0;
                font-size: 16px;
                color: #666;
            }
            QLabel:hover {
                background-color: #e0e0e0;
                border-color: #888;
            }
        """)
        
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if urls and urls[0].toLocalFile().lower().endswith('.pdf'):
                event.acceptProposedAction()
                self.setStyleSheet("""
                    QLabel {
                        border: 3px dashed #4CAF50;
                        border-radius: 10px;
                        padding: 50px;
                        background-color: #e8f5e9;
                        font-size: 16px;
                        color: #2e7d32;
                    }
                """)
                
    def dragLeaveEvent(self, event):
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #aaa;
                border-radius: 10px;
                padding: 50px;
                background-color: #f0f0f0;
                font-size: 16px;
                color: #666;
            }
            QLabel:hover {
                background-color: #e0e0e0;
                border-color: #888;
            }
        """)
        
    def dropEvent(self, event: QDropEvent):
        files = [url.toLocalFile() for url in event.mimeData().urls()]
        for file_path in files:
            if file_path.lower().endswith('.pdf'):
                self.file_dropped.emit(file_path)
        
        # Reset style
        self.setStyleSheet("""
            QLabel {
                border: 3px dashed #aaa;
                border-radius: 10px;
                padding: 50px;
                background-color: #f0f0f0;
                font-size: 16px;
                color: #666;
            }
            QLabel:hover {
                background-color: #e0e0e0;
                border-color: #888;
            }
        """)


class OCRApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.workers = []
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("PDF OCR Tool")
        self.setGeometry(100, 100, 600, 500)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Drop area
        self.drop_area = DropArea("Drag and Drop PDF Files Here\n\nor click Browse button")
        self.drop_area.file_dropped.connect(self.process_file)
        layout.addWidget(self.drop_area)
        
        # Browse button
        self.browse_btn = QPushButton("Browse for PDF...")
        self.browse_btn.clicked.connect(self.browse_file)
        layout.addWidget(self.browse_btn)
        
        # Log area
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setMaximumHeight(200)
        layout.addWidget(self.log_area)
        
        # Clear log button
        self.clear_btn = QPushButton("Clear Log")
        self.clear_btn.clicked.connect(self.log_area.clear)
        layout.addWidget(self.clear_btn)
        
        self.log("Ready. Drag and drop PDF files to process them with OCRmyPDF.")
        
    def browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select PDF File",
            "",
            "PDF Files (*.pdf)"
        )
        if file_path:
            self.process_file(file_path)
        
    def process_file(self, file_path):
        if not os.path.exists(file_path):
            self.log(f"Error: File not found: {file_path}", error=True)
            return
            
        self.log(f"Processing: {os.path.basename(file_path)}")
        
        # Create worker thread
        worker = OCRWorker(file_path)
        worker.finished.connect(self.on_ocr_finished)
        worker.finished.connect(worker.deleteLater)
        self.workers.append(worker)
        worker.start()
        
    def on_ocr_finished(self, filename, success, message):
        if success:
            self.log(f"✓ {message}", success=True)
        else:
            self.log(f"✗ {filename}: {message}", error=True)
            
    def log(self, message, success=False, error=False):
        if success:
            color = "green"
        elif error:
            color = "red"
        else:
            color = "black"
        self.log_area.append(f'<span style="color: {color};">{message}</span>')


def main():
    app = QApplication(sys.argv)
    window = OCRApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
