import json
from browser import *
from browser.local_storage import storage
from list import word_list

word_bar = document.querySelector('.left-pan')
close_btn = document.querySelector('.close-btn')
modal_overlay = document.querySelector('.modal-overlay')
save_btn, delete_all_btn, add_btn = document.querySelectorAll('.action-btn')

def word_fill(a):
    word_bar.html += f'''
                <div class="word-row">
                    <div class="word-info">
                        <span class="word-title">{a['word']}</span>
                        <span class="word-transcription">{a['transc']}</span>
                    </div>
                    <div class="delete-btn">
                        <img src="../../assets/images/delete.png" alt="">
                    </div>
                </div>'''

def delete_word(event):
    row = event.currentTarget.closest('.word-row')
    word_text = row.querySelector('.word-title').text
    user_dict[:] = [i for i in user_dict if i['word'] != word_text]
    storage['user_data'] = json.dumps(user_dict)
    row.remove()

def add_word(event):
    # Берём только те слова из word_list, которых ещё нет у пользователя
    existing = {item['word'] for item in user_dict}
    available = [item for item in word_list if item['word'] not in existing]

    if not available:
        return  # Все слова из списка уже добавлены

    new_word = random.choice(available)
    user_dict.append(new_word)
    storage['user_data'] = json.dumps(user_dict)
    word_fill(new_word)

# CODE


# ONLOAD
user_data = storage.get('user_data')
user_dict = (json.loads(user_data) if user_data else [])

for i in user_dict:
    word_fill(i)
delete_btn = document.querySelectorAll('.delete-btn')
for i in delete_btn:
    i.bind('click', delete_word)


close_btn.bind('click', lambda _: setattr(modal_overlay.style, 'display', 'none'))

delete_all_btn.bind('click', lambda _: [storage.pop('user_data', None), word_bar.clear()])

add_btn.bind('click', lambda _: setattr(modal_overlay.style, 'display', 'flex'))
storage['user_data'] = json.dumps(word_list)


# # Безопасное чтение (вернет None или значение по умолчанию, если ключа нет)
# theme = storage.get('theme', 'light')

# # 3. Удаление конкретного ключа
# del storage['score']

# # 4. Очистка всего хранилища для текущего сайта
# storage.clear()
