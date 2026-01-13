
import google.generativeai as genai

genai.configure(api_key="AIzaSyDg8EDn4DafwiCFs6hjaab7QTWJqwwUgLg")

for m in genai.list_models():
    print(m.name)