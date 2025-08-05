import os
from django.conf import settings
from django.shortcuts import render
from .tts_utils import dummy_tts  # Your existing TTS function


def index(request):
    output_file_url = None
    text = ""

    if request.method == "POST":
        text = request.POST.get("text_input", "")

        if text:
            generated_dir = os.path.join(settings.MEDIA_ROOT, "generated")
            os.makedirs(generated_dir, exist_ok=True)
            output_filename = "dummy_tts.wav"
            output_path = os.path.join(generated_dir, output_filename)

            dummy_tts(text, output_path)

            output_file_url = f"/media/generated/{output_filename}"

    return render(request, "voice_app/index.html", {
        "output_file": output_file_url,
        "text_input": text,
    })
