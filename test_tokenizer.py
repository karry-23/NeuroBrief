from transformers import pipeline

pipe = pipeline("summarization", model="facebook/bart-large-cnn")
print(f"BART Tokenizer max len: {pipe.tokenizer.model_max_length}")

pipe_mt5 = pipeline("summarization", model="csebuetnlp/mT5_multilingual_XLSum")
print(f"mT5 Tokenizer max len: {pipe_mt5.tokenizer.model_max_length}")
