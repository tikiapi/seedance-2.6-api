"""References: your product in your place: name each photo in the prompt."""

from tikiapi import make

make(
    "references",
    model="seedance-2.6",
    prompt="The bottle from @Image1 stands on the counter of the beach bar from @Image2. A hand slides it towards the camera, the label stays sharp, the string lights sway. Slow push-in, waves and a quiet ukulele",
    images=[
        "https://raw.githubusercontent.com/tikiapi/seedance-2.6-api/main/assets/inputs/bottle.jpg",
        "https://raw.githubusercontent.com/tikiapi/seedance-2.6-api/main/assets/inputs/beach-bar-night.jpg",
    ],
    duration=5,
    aspect_ratio="9:16",
    resolution="720p",
)
