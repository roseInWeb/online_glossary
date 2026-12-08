import json
from browser import *
from browser.local_storage import storage
from list import word_list


word_bar = document.querySelector('.left-pan')
close_btn = document.querySelector('.close-btn')
modal_overlay = document.querySelector('.modal-overlay')
cancel_add_btn = document.querySelector('.btn-secondary')
send_add_btn = document.querySelector('.btn-primary')
save_btn, delete_all_btn, add_btn = document.querySelectorAll('.action-btn')


def vis_modal(disp):
    setattr(modal_overlay.style, 'display', disp)

def delete_word(event):
    row = event.currentTarget.closest('.word-row')
    word_text = row.querySelector('.word-title').text
    user_dict[:] = [i for i in user_dict if i['word'] != word_text]
    storage['user_data'] = json.dumps(user_dict)
    row.remove()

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
    for i in delete_btn:
        i.bind('click', delete_word)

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


close_btn.bind('click', lambda _: vis_modal('none'))

delete_all_btn.bind('click', lambda _: (storage.pop('user_data', None), word_bar.clear()))

add_btn.bind('click', lambda _: vis_modal('flex'))

add_window_param = [document.querySelector(f'#{i}') for i in ['word', 'transcription', 'translation']]
send_add_btn.bind('click', lambda _: (add_word([i.value.split(' + ') for i in add_window_param]), window_clear(add_window_param), vis_modal('none')))
cancel_add_btn.bind('click', lambda _: (window_clear(add_window_param), vis_modal('none')))