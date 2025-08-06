from transformers import pipeline

ner = pipeline("ner", model="dslim/bert-base-NER", grouped_entities=True)
text = input("Enter text to extract keywords:\n")
keywords = ner(text)
print("\nExtracted Keywords:")
for entity in keywords:
    print(entity['word'])


import gradio as gr

def greet(name):
    return "Hello " + name + "!!"

demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch()
