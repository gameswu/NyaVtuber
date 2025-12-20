# NyaVtuber

> This project is based on [Open-LLM-Vtuber](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber), [AstrBot](https://github.com/AstrBotDevs/AstrBot) and [fish-speech](https://github.com/fishaudio/fish-speech).

NyaVtuber is an open-source AI VTuber project that leverages large language models (LLMs) to create an interactive virtual YouTuber experience.

## Demo
<!-- TODO: A demo video here -->

## Usage
1. Preparation of local tts by fish-speech
    - Clone the fish-speech repository and follow the instructions in the README to set up the TTS system: 
        ```bash
        git clone https://github.com/fishaudio/fish-speech.git
        cd fish-speech
        ```

    - Copy the modified file `vq_manager.py` in `src/fish-speech_s/` to the fish-speech installation directory `path/to/fish-speech/fish_speech/inference_engine/`, replacing the existing file.

    - After setting up fish-speech, run the server:
        ```bash
        # Example command to run the API server with specific checkpoints and configurations
        python -m tools.api_server --listen 0.0.0.0:6006 --llama-checkpoint-path "checkpoints/openaudio-s1-mini" --decoder-checkpoint-path "checkpoints/openaudio-s1-mini/codec.pth" --decoder-config-name modded_dac_vq --compile --device cuda
        ```

    - Generate the reference voice on the API doc page. As an example, open the site `http://127.0.0.1:6006/#/` in your browser and find the api as the figure below. Directly choose the audio file and input text to generate the reference voice.

    <div align="center">
    <img src="assets/images/generate_voice.png" alt="fish-speech API" width="800"/>
    </div>

> [!NOTE]
>
> `id` parameter in the API is used to specify the reference voice and it will be used in following steps.

2. Preparation of Open-LLM-VTuber
    - Download the release version of AstrBot and Open-LLM-Vtuber from their respective GitHub repositories. Refer to their documentation for installation instructions.

    - Copy the source code in `src/Open-LLM-VTuber_s/` to the Open-LLM-VTuber installation directory `path/to/Open-LLM-VTuber/src/open_llm_vtuber/`. There are some modified files and new files added.

    - Modify the configuration file `conf.yaml` as follows:
        ```yaml
        # exsisting configuration
        agent_config:
          conversation_agent_choice: 'astr_agent' # 对话代理选择

          agent_settings:
            # exsisting agent settings ...
            # Add the following AstrBot agent settings
            astr_agent:
              llm_url: 'ws://localhost:8080/ws' # AstrBot 服务的 WebSocket URL
              # 是否在第一句回应时遇上逗号就直接生成音频以减少首句延迟
              faster_first_response: True
              # 句子分割方法：'regex' 或 'pysbd'
              segment_method: 'pysbd'
              # 是否使用 MCP（Model Context Protocol）
              use_mcpp: False
              # 中断方法：'system' 或 'user'
              interrupt_method: 'user'
        
        # exsisting configuration
        tts_config:
          tts_model: 'fish_local_tts' # 使用的文本转语音模型
            # exsisting tts model options ...
            # Add the following Fish TTS local model configuration
          fish_local_tts:
            host: 'http://localhost' # Fish TTS 本地服务器主机
            port: 6006 # Fish TTS 本地服务器端
            speaker_id: '' # 说话人 ID

        # exsisting configuration
        ```

    - Specify modified live2d model configurations as needed.

3. Preparation of AstrBot
    - Copy the plugins in `src/AstrBot_s/` to the AstrBot installation directory `path/to/AstrBot/data/plugins/`.

    - Config the adapter plugin in AstrBot WebUI and other plugins as needed.