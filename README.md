# Image Processing Project

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green.svg)](https://opencv.org/)

A comprehensive Python-based image processing library and toolkit designed for performing various image enhancement, filtering, and morphological operations. This project provides an object-oriented interface to common computer vision tasks using OpenCV and Matplotlib.

---

## 📖 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Requirements](#-requirements)
- [License](#-license)
- [Author](#-author)

---

## ✨ Features

- **Image Enhancement**: Improve image quality using Histogram Equalization.
- **Edge Detection**: Detect boundaries within images using the Canny edge detection algorithm.
- **Image Smoothing**: Apply Gaussian Blur to reduce noise and detail.
- **Image Sharpening**: Enhanced image details using Laplacian filters.
- **Histogram Plotting**: Visualize pixel intensity distributions.
- **Morphological Operations**:
  - **Erosion**: Shrink image regions.
  - **Dilation**: Expand image regions.
  - **Opening**: Erosion followed by dilation (removes small noise).
  - **Closing**: Dilation followed by erosion (closes small holes).
- **Interactive Notebook**: Explore and test algorithms in a Jupyter environment.

---

## 🛠 Tech Stack

- **Language**: Python 3.x
- **Libraries**:
  - `OpenCV`: Core computer vision algorithms.
  - `Matplotlib`: Data visualization and image plotting.
  - `NumPy`: Numerical processing and array manipulations.

---

## 📂 Project Structure

```bash
.
├── code
│   ├── code.ipynb          # Jupyter notebook for development and testing
│   ├── image_processing.py # Core ImageProcessing class implementation
│   └── main.py             # Entry point for script execution
├── images
│   └── [Sample Images]     # Sample images for testing
├── video
│   └── image processing.mp4 # Demonstration video
├── main.py                 # (Duplicate entry point for convenience)
├── requirements.txt        # Project dependencies
└── README.md              # Project documentation
```

---

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/MahmouddSalama/image-processing-project.git
   cd image-processing-project
   ```

2. **Set up a virtual environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 💡 Usage

### Running the Script
To see the image processing operations in action, run the `main.py` file:

```bash
python main.py
```

### Example Code Snippet
```python
from code.image_processing import ImageProcessing

# Initialize the processor with an image
img_proc = ImageProcessing("images/example.jpg")

# Perform edge detection
edges = img_proc.edge_detection()

# Enhance image contrast
enhanced = img_proc.enhance_image()

# Apply sharpening
img_proc.image_sharpening()
```

### Interactive Exploration
You can also open the Jupyter notebook in the `code/` directory to experiment with individual functions:
```bash
jupyter notebook code/code.ipynb
```

---

## ⚙️ Configuration

The project uses relative paths for image loading. Ensure your images are placed in the `images/` directory. You can modify the `main.py` file to point to different images.

---

## 📋 Requirements

- Python 3.8 or higher
- `opencv-python`
- `matplotlib`
- `numpy`

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Mahmoud Salama**
- GitHub: [@MahmouddSalama](https://github.com/MahmouddSalama)

---

## 🏁 Acknowledgements

- [OpenCV Documentation](https://docs.opencv.org/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)
- [NumPy Documentation](https://numpy.org/doc/)
