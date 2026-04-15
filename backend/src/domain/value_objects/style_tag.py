from enum import Enum


class StyleTag(str, Enum):
    STREETWEAR = "streetwear"
    MINIMAL = "minimal"
    CASUAL = "casual"
    PREPPY = "preppy"
    SPORTY = "sporty"
    EDGY = "edgy"
    ROMANTIC = "romantic"
    OVERSIZED = "oversized"
    FITTED = "fitted"
    MONOCHROME = "monochrome"
    LAYERING = "layering"
    CARGO = "cargo"


class WeatherTag(str, Enum):
    COLD = "cold"
    COOL = "cool"
    MILD = "mild"
    WARM = "warm"
    HOT = "hot"
    RAINY = "rainy"
    LAYERING = "layering"
