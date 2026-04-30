import re
import sys
import time

print("Вставь текст для анализа")
print("Скрипт может ошибаться, от 3-4% совпадений=может быть ИИ")

features = {
    "symbolism": [r"выступает символом", r"символизирует", r"играет (?:важную|ключевую|значительную) роль", r"ключевой момент", r"поворотный момент", r"неизгладимый след"],
    "media_mentions": [r"освещал(?:ся|ась|ось|ись|ались|ились)", r"независимое освещение", r"согласно документам", r"упомянуло"],
    "surface_analysis": [r"обеспечивает", r"выделяет", r"подчёркивает", r"отражает", r"демонстрирует", r"содействует", r"призван"],
    "promotional": [r"богатый", r"яркий", r"разнообразный", r"уникальный", r"главный символ", r"сердце страны", r"крупнейшее в мире", r"огромный"],
    "didactic": [r"важно отметить", r"стоит учесть", r"крайне важно"],
    "summary_section": [r"вкратце", r"в заключение", r"подводя итог"],
    "problems_future": [r"несмотря на", r"сталкивается с проблемами"],
    "dialog": [r"я надеюсь", r"конечно", r"попробуйте", r"безусловно", r"сообщите мне", r"дайте мне знать", r"вымышленная статья", r"черновик статьи", r"в стиле википедии", r"в соответствии с правилами"],
    "disclaimer": [r"по состоянию на", r"информация ограничена"],
    "weasel_words": [r"по словам экспертов", r"считается", r"описывается как", r"способствуя", r"единого мышления", r"единого направления"],
    "extremes": [r"от .+ до .+"],
    "long_dash": [r" — "],
    "markdown_bold": [r"\*\*[А-Яа-я ]+:\*\*", r"\*\*.+?\*\*"],
    "colon_list": [r"[А-Я][а-я]+:\s*[А-Я]"],
    "rule_of_three": [r"(?:[^.!?]+,){2}[^.!?]+(?:и |,)[^.!?]+"],
    "emojis": [r"[\U0001F600-\U0001F64F]"],
    "numbered_prompt": [r"Что посмотреть в \w+:"],
    "cultural_cliche": [r"культурное наследие", r"всемирного наследия", r"главный магнит", r"ключевые объекты"],
    "wikipedia_self_reference": [r"эта статья", r"в этой статье"],
    "acronyms": [r"[A-Z]{2,}(?:\s*\([^)]+\))"],
    "bureaucratic": [r"сочетает в себе", r"визуальные стратегические инструменты", r"сократить разрыв", r"реализацией", r"единого мышления", r"единого направления"]
}

def analyze(text):
    words = len(text.split())
    if words == 0:
        return 0.0
    
    text_lower = text.lower()
    total_matches = 0
    
    for patterns in features.values():
        for pattern in patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE | re.DOTALL)
            total_matches += len(matches)
    
    ai_score = (total_matches / (words / 50)) * 5
    ai_score = min(95.0, ai_score)
    
    human_bonus = 0
    
    if re.search(r'\b(хренов[ыо]|хуй|пизд|бля|нах|еба|залуп|муд|срать|посрал|поссать|нахуй|говно)\b', text, re.IGNORECASE):
        human_bonus += 25
    if re.search(r'\b(спасибо|извиня[юе]сь|пожалуйста|привет|здравствуй)\b', text, re.IGNORECASE):
        human_bonus += 5
    if re.search(r'\([^)]{10,}\)', text):
        human_bonus += 10
    if re.search(r'\n   [А-Я]', text):
        ai_score += 15
    if re.search(r'[А-Я][а-я]+:\s*\n', text):
        ai_score += 10
    
    final_score = max(0.0, min(100.0, ai_score - human_bonus))
    return round(final_score, 1)

if __name__ == "__main__":
    if sys.platform == "win32":
        import msvcrt
        text = ""
        last_len = 0
        no_change_time = None
        
        while True:
            if msvcrt.kbhit():
                char = msvcrt.getwch()
                if char == '\r':
                    continue
                elif char == '\x03':
                    break
                elif char == '\x1a':
                    break
                else:
                    text += char
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    last_len = len(text)
                    no_change_time = None
            else:
                if last_len > 0 and no_change_time is None:
                    no_change_time = time.time()
                elif no_change_time and time.time() - no_change_time > 0.3:
                    break
            time.sleep(0.01)
        print("\n")
    else:
        print("ctrl+d")
        text = sys.stdin.read()
    
    if text.strip():
        result = analyze(text)
        print(f"процент совпадений: {result}%")
        if result > 10:
            print("текст похож на написанный нейросетью")
        else:
            print("текст вероятно написан человеком")
    else:
        print("Нет текста")