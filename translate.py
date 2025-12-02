from googletrans import Translator

def Translate_Text(text, to_lang):
    translator = Translator()
    result = translator.translate(text, dest=to_lang)
    return result.text

def Translated_file(name, to_lang):
    with open(name, 'r', encoding='utf-8') as f:
        text = f.read()

    # թարգմանում ենք
    translator = Translator()
    result = translator.translate(text, dest=to_lang)

    # թարգմանած ֆայլի անունը
    output_filename = f"translated_{name}"

    # գրում ենք ֆայլի մեջ
    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write(result.text)

    return output_filename


