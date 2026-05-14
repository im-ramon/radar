# Vehicle Speed Detection MVP

Este projeto é um MVP funcional para detecção de excesso de velocidade de veículos utilizando Python, YOLOv8 e OpenCV.

## Funcionalidades
- Detecção de veículos (carro, moto, ônibus, caminhão) usando YOLOv8.
- Rastreamento persistente de veículos (ByteTrack).
- Estimativa de velocidade baseada em duas linhas de medição.
- Alertas de excesso de velocidade no console e em arquivo JSON.
- Overlay visual em tempo real.

## Estrutura do Projeto
- `app.py`: Script principal que orquestra o sistema.
- `config.py`: Centraliza todas as configurações (limites, linhas, caminhos).
- `core/`: Módulos principais (detector, estimador, fonte de vídeo, alertas).
- `logs/`: Armazena os registros de excesso de velocidade em JSON.
- `videos/`: Local para arquivos de vídeo de teste.

## Como Rodar

### 1. Requisitos
- Python 3.12+
- Câmera IP (RTSP) ou arquivo de vídeo .mp4.

### 2. Instalação
```bash
pip install -r requirements.txt
```

### 3. Execução
```bash
python app.py
```

## Configuração e Calibração

Todas as configurações estão no arquivo `config.py`.

### Trocar vídeo local por RTSP
Altere a variável `VIDEO_SOURCE` em `config.py`:
```python
VIDEO_SOURCE: str = "rtsp://usuario:senha@ip:554/stream"
```

### Calibrar Linhas de Medição
1. Defina as posições Y das linhas A e B em pixels:
   - `LINE_A_Y`: Primeira linha (entrada).
   - `LINE_B_Y`: Segunda linha (saída).
2. Meça a distância real (em metros) entre essas duas linhas no mundo real e configure:
   - `REAL_DISTANCE_METERS`: Distância em metros.

### Ajustar Limite de Velocidade
Altere `SPEED_LIMIT` em `config.py`.

## Observações Técnicas
- O sistema assume que os veículos cruzam a Linha A e depois a Linha B (movimento descendente no vídeo).
- Para maior precisão, as linhas devem estar em uma área do vídeo onde a perspectiva é minimizada ou compensada pela distância real.
- O uso de `time.time()` permite que o sistema funcione corretamente tanto com arquivos de vídeo quanto com transmissões em tempo real (RTSP), adaptando-se à velocidade de processamento.
