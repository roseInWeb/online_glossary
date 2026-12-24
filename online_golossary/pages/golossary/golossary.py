import json
from browser import document, window, html
from browser.local_storage import storage


word_bar = document.querySelector('.left-pan')
close_btn = document.querySelectorAll('.close-btn')
modal_overlay = document.querySelector('.modal-overlay')
add_card_window = document.querySelector('.add-card-window')
show_card_window = document.querySelector('.show-card-window')
cancel_add_btn = document.querySelector('.btn-secondary')
send_add_btn = document.querySelector('.btn-primary')
save_btn, delete_all_btn, add_btn = document.querySelectorAll('.action-btn')


def vis_modal(ev, disp):
    setattr(ev.style, 'display', disp)
    setattr(modal_overlay.style, 'display', disp)

def delete_word(event):
    row = event.currentTarget.closest('.word-row')
    word_text = row.querySelector('.word-title').text
    user_dict[:] = [i for i in user_dict if i['word'] != word_text]
    storage['user_data'] = json.dumps(user_dict)
    row.remove()


def get_card_name(event):
    row = event.currentTarget.closest('.word-row')
    word_text = row.querySelector('.word-title').text
    res = next((i for i in user_dict if i['word'] == word_text), None)
    return res


view_word_title = document.querySelector('.view-word-title')
view_word_transcription = document.querySelector('.view-word-transcription')
view_word_translation = document.querySelector('.view-word-translation')

def card_fill(card):
    view_word_title.text = card['word']
    view_word_transcription.text = card['transc']
    view_word_translation.text = '; '.join(card['transl'])

def word_fill(a):
    s = ''
    for i in a:
        s += f'''
                    <div class="word-row">
                        <div class="word-info">
                            <span class="word-title">{i['word']}</span>
                            <span class="word-transcription">{i['transc']}</span>
                        </div>
                        <div class="delete-btn">
                            <img src="../../assets/images/delete.png" alt="">
                        </div>
                    </div>'''
    word_bar.html = s
    delete_btn = document.querySelectorAll('.delete-btn')
    cards = document.querySelectorAll('.word-row')
    for i in delete_btn:
        i.bind('click', delete_word)
    for i in cards:
        i.bind('click', lambda event: (vis_modal(show_card_window, 'flex'), card_fill(get_card_name(event))))
        

def add_word(word):
    new_word = {
        'word': f'{word[0][0]}',
        'transc': f'[{word[1][0]}]',
        'transl': word[2],
    }
    user_dict.append(new_word)
    storage['user_data'] = json.dumps(user_dict)
    word_fill(user_dict)

def window_clear(block):
    for i in block:
        i.value = ''

# ONLOAD
user_data = storage.get('user_data')
user_dict = (json.loads(user_data) if user_data else [])

word_fill(user_dict)


for i in close_btn: 
    i.bind('click', lambda _: (vis_modal(add_card_window, 'none'), vis_modal(show_card_window, 'none')))

delete_all_btn.bind('click', lambda _: ((storage.pop('user_data', None), word_bar.clear()) if (window.confirm('Вы точно хотите удалить весь список слов?')) else None))

add_btn.bind('click', lambda _: vis_modal(add_card_window, 'flex'))

add_window_param = [document.querySelector(f'#{i}') for i in ['word', 'transcription', 'translation']]
send_add_btn.bind('click', lambda _: (add_word([i.value.split(' + ') for i in add_window_param]), window_clear(add_window_param), vis_modal(add_card_window, 'none')))
cancel_add_btn.bind('click', lambda _: (window_clear(add_window_param), vis_modal(add_card_window, 'none')))


def download_text(filename, text):
    blob = window.Blob.new([text], {'type': 'text/plain;charset=utf-8'})
    url = window.URL.createObjectURL(blob)
    link = html.A(href=url, download=filename)
    document <= link
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)

def on_button_click(ev):
    text = ''
    for index, item in enumerate(user_dict, start = 1):
        text += f'{index}. {item['word'].capitalize()} - {item['transc']} - {'; '.join(item['transl'])}\n'
    download_text('golossary.txt', text)


save_btn.bind('click', on_button_click)


