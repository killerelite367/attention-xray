# Attention X-Ray

**See what a transformer sees.** A one-page web app that runs three BERT-family transformer models directly in the browser (no server, no API key) and shows what they do with your sentence.

Mini project for the NVIDIA DLI certificate **Building Transformer-Based Natural Language Processing Applications**.

## What it does

| Feature | What you see | Course module |
|---|---|---|
| Attention map | Heatmap of softmax(QKᵀ/√d) across every token; click a token to see where it "looks" | Introduction to Transformers |
| Attention by hand | 3-token example worked step by step: Q·Kᵀ → ÷√d → softmax → weighted sum of V | Introduction to Transformers (computing the self-attention matrix) |
| Same word, different meaning | Cosine similarity of "bank" in three sentences vs a static Word2Vec vector (always 1.00) | Text embeddings: Word2Vec → RNN → Transformers |
| Named entities | People, organisations, locations and misc highlighted with confidence scores | Self-supervision, BERT and beyond (NER) |
| Sentiment | Positive/negative probability from a fine-tuned classifier | Self-supervision, BERT and beyond (text classification) |
| Speed test | int8-quantised vs fp32 model: download size, median latency, prediction match | Inference and deployment (optimisation, as with TensorRT) |

## Models (from Hugging Face, ONNX format)

- `Xenova/bert-base-uncased` provides contextual embeddings for the attention map and the context demo.
- `Xenova/bert-base-NER` handles named-entity recognition (BERT fine-tuned on CoNLL-2003).
- `Xenova/distilbert-base-uncased-finetuned-sst-2-english` handles sentiment (DistilBERT fine-tuned on SST-2).

Runtime: [Transformers.js](https://github.com/huggingface/transformers.js) 3.5.1 on ONNX Runtime Web (WebAssembly).

### A note on the attention map

The browser ONNX export of BERT does not output its internal attention weights (12 layers × 12 heads). The map therefore uses the course formula, softmax(QKᵀ/√d), with BERT's final-layer contextual embeddings (mean-centred, d = 768) as both Q and K. It shows which tokens BERT now represents as related. It is not the weight of one specific head. The page says this next to the map.

## Run it locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Or open `index.html` through any static server (`python -m http.server 8000`). The first run downloads about 290 MB of models. After that the browser caches them.

## How it is hosted

`streamlit_app.py` hands `index.html` to the browser through Streamlit Community Cloud. The models run on the visitor's own device with Transformers.js, so the Streamlit server needs no GPU and stays free.

## Ideas to extend

- Run on WebGPU (`device: 'webgpu'`) and add it to the speed test.
- Fine-tune a biomedical BERT on the NCBI-disease dataset in Colab, export it to ONNX and add a "disease spotter" tab, as in the course lab.
- Export a BERT with `output_attentions=True` to show the real per-head attention for each layer.

---

## LinkedIn post (draft)

> I just completed NVIDIA's Deep Learning Institute course **Building Transformer-Based Natural Language Processing Applications**, and built a small project to show what I learned: **Attention X-Ray** 🔍
>
> Type any sentence and three transformer models run directly in your browser, with no server:
> • An **attention map** shows how each token relates to the others, using the softmax(QKᵀ/√d) formula from the course, plus a step-by-step worked example
> • A **context demo** shows why "bank" (river) and "bank" (money) get different vectors in BERT, unlike Word2Vec
> • **Named-entity recognition** highlights people, organisations and places
> • **Sentiment classification** with a fine-tuned DistilBERT
> • A **deployment speed test** compares int8-quantised and fp32 models for size and latency
>
> The biggest takeaways for me: self-attention is what replaced RNNs, and pre-trained models fine-tune well for tasks like NER and classification. I also learned that optimisation decides whether a model is practical to deploy.
>
> 🔗 Try it: <your Streamlit app link>
> 💻 Code: https://github.com/killerelite367/attention-xray
>
> #NVIDIA #DeepLearning #NLP #Transformers #MachineLearning #AI
