"""Impressao da voz com o Resemblyzer (Apache 2.0)."""
import torch
from resemblyzer import VoiceEncoder, preprocess_wav
_l = torch.load; torch.load = lambda *a, **k: _l(*a, **{**k, 'weights_only': False})      # so o arquivo de pesos que vem dentro do pacote, em formato antigo
_enc = VoiceEncoder('cpu', verbose=False); torch.load = _l
impressao = lambda y: _enc.embed_utterance(preprocess_wav(y, 16000))
