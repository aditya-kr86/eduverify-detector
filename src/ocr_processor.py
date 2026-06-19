from PIL import Image
import io

class ImageProcessor:
    @staticmethod
    def process_image_bytes(uploaded_file) -> Image.Image:
        """Converts uploaded file buffer into a standard PIL Image instance."""
        try:
            image = Image.open(uploaded_file)
            return image
        except Exception as e:
            raise ValueError(f"Failed to process image payload: {str(e)}")