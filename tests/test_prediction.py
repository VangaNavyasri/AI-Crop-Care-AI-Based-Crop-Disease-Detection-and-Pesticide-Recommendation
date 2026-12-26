from PIL import Image

from utils.prediction import preprocess_image
from utils.recommendations import get_recommendation


def test_preprocess_image():

    image = Image.new(
        "RGB",
        (300, 300),
        color="green"
    )

    result = preprocess_image(image)

    assert result.shape == (1, 224, 224, 3)


def test_healthy_recommendation():

    result = get_recommendation("healthy")

    assert result["status"] == "Healthy Leaf"


def test_unknown_disease():

    result = get_recommendation("unknown_disease")

    assert "treatment" in result