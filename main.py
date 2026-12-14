import os

# One fill-in prompt formula plus one filled example. Each photographic
# decision is a named slot whose fill is one or two words, so a seller
# changes only the bracketed words for a new product and pastes the rest
# into an image tool as-is. The example mirrors the template slot for
# slot to prove nothing else needs rewriting.
ENTRY = (
    'FORMULA: "Studio e-commerce photo of one [PRODUCT + material/finish], '
    "centred, 70% of frame, on [SURFACE], seamless [BACKGROUND] backdrop, "
    "[LIGHTING], [CAMERA ANGLE], [LENS] lens at f/8, all in focus, "
    "[STYLE + grade], true-to-life colour, any label crisp and readable, "
    "undistorted proportions, soft contact shadow, square 1:1 crop, no "
    '[NEGATIVES]."\n'
    'EXAMPLE: "Studio e-commerce photo of one matte-black aluminium bottle, '
    "centred, 70% of frame, on grey stone, seamless pale-grey backdrop, "
    "softbox-left reflector-fill, eye-level three-quarter, 85mm lens at "
    "f/8, all in focus, clean premium neutral-grade, true-to-life colour, "
    "any label crisp and readable, undistorted proportions, soft contact "
    'shadow, square 1:1 crop, no hands, props, warped text, glare, duplicates."'
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
