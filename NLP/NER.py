# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

sentence = " The Eiffel tower was built from 1887 to 1889 by Gustave Eiffel, whose company specialized in building metal framework and structures."
sentence

import nltk
nltk.download('punkt_tab')

import nltk
words=nltk.word_tokenize(sentence)

words

import nltk
nltk.download('averaged_perceptron_tagger_eng')

tag_elements=nltk.pos_tag(words)
import nltk
nltk.download('maxent_ne_chunker_tab')

nltk.download('words')

nltk.ne_chunk(tag_elements).draw()
