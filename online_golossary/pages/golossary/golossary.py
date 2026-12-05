from browser import *
from browser.local_storage import storage
from list import word_list
word_bar = document.querySelector('.left-pan')
def word_fill(a):
    word_bar.html += f'''
                <div class="word-row">
                    <div class="word-info">
                        <span class="word-title">{a['word']}</span>
                        <span class="word-transcription">{a['transcr']}</span>
                    </div>
                    <div class="delete-btn">
                        <img src="../../assets/images/delete.png" alt="">
                    </div>
                </div>'''

for i in word_list:
    word_fill(i)

storage['username'] = 'Alex'
storage['score'] = '150'  # Важно: значения всегда хранятся как строки

# 2. Чтение данных
if 'username' in storage:
    print(f"Привет, {storage['username']}!")

# # Безопасное чтение (вернет None или значение по умолчанию, если ключа нет)
# theme = storage.get('theme', 'light')

# # 3. Удаление конкретного ключа
# del storage['score']

# # 4. Очистка всего хранилища для текущего сайта
# storage.clear()
