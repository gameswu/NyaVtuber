from loguru import logger
from typing import Literal
from .tts_interface import TTSInterface
import aiohttp

class TTSEngine(TTSInterface):
    """
    Fish Local TTS that calls the FishTTS local service.
    """

    file_extension: str = "wav"

    def __init__(
        self,
        host: str = "http://localhost",
        port: int = 6006,
        speaker_id: str = "",
    ):
        """
        Initialize the Fish Local TTS.

        Args:
            host (str): The host address of the Fish Local TTS service.

            port (int): The port number of the Fish Local TTS service.

            speaker_id (str): The ID of the speaker voice to be used.

        """

        logger.info(
            f"\nFish Local TTS initialized with host: {host}, port: {port}, speaker_id: {speaker_id}"
        )

        self.base_url = f"{host}:{port}"
        self.speaker_id = speaker_id

    async def async_generate_audio(self, text, file_name_no_ext=None):
        file_name = self.generate_cache_file_name(file_name_no_ext, self.file_extension)

        tts_url = f"{self.base_url}/v1/tts"

        headers = {
            "accept": "*/*",
            "Content-Type": "application/json"
        }

        payload = {
            "text": text,
            "chunk_length": 200,
            "format": self.file_extension,
            "references": [],
            "reference_id": self.speaker_id,
            "seed": None,
            "use_memory_cache": "off",
            "normalize": True,
            "streaming": False,
            "max_new_tokens": 1024,
            "top_p": 0.8,
            "repetition_penalty": 1.1,
            "temperature": 0.8
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(tts_url, headers=headers, json=payload) as resp:
                if resp.status != 200:
                    logger.critical(f"\nError: Fish Local TTS failed to generate audio: {resp.status}")
                    logger.error(f"Response: {await resp.text()}")
                    return None

                if resp.headers.get("Content-Type") == "audio/wav":
                    audio_data = await resp.read()

                    # Write to file
                    with open(file_name, "wb") as f:
                        f.write(audio_data)

                    logger.info("Audio file saved successfully.")
                    return file_name
                else:
                    logger.error(f"Unexpected response: {await resp.text()}")
                    return None

    def generate_audio(self, text: str, file_name_no_ext=None) -> str:
        """
        Synchronous implementation of generate_audio.
        This method generates the audio file and returns its path.

        Args:
            text (str): The text to convert to speech.
            file_name_no_ext (str, optional): The base name of the file without extension.

        Returns:
            str: The path to the generated audio file.
        """
        file_name = self.generate_cache_file_name(file_name_no_ext, self.file_extension)

        tts_url = f"{self.base_url}/v1/tts"

        headers = {
            "accept": "*/*",
            "Content-Type": "application/json"
        }

        payload = {
            "text": text,
            "chunk_length": 200,
            "format": self.file_extension,
            "references": [],
            "reference_id": self.speaker_id,
            "seed": None,
            "use_memory_cache": "off",
            "normalize": True,
            "streaming": False,
            "max_new_tokens": 1024,
            "top_p": 0.8,
            "repetition_penalty": 1.1,
            "temperature": 0.8
        }

        try:
            import requests
            response = requests.post(tts_url, headers=headers, json=payload)

            if response.status_code != 200:
                logger.critical(f"\nError: Fish Local TTS failed to generate audio: {response.status_code}")
                logger.error(f"Response: {response.text}")
                return None

            if response.headers.get("Content-Type") == "audio/wav":
                with open(file_name, "wb") as f:
                    f.write(response.content)

                logger.info("Audio file saved successfully.")
                return file_name
            else:
                logger.error(f"Unexpected response: {response.text}")
                return None
        except Exception as e:
            logger.error(f"Failed to generate audio: {e}")
            return None