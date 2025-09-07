import re
import os

class SimpleTokenizerV1:
    def __init__(self, vocab):
        self.str_to_int = vocab
        self.int_to_str = {i:s for s,i in vocab.items()}
        
    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]
        
        #all_tokens = sorted(list(set(preprocessed)))
        #all_tokens.extend(["<|endoftext|>", "<|unk|>"])
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = "".join([self.int_to_str[i] for i in ids])
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text
    
if __name__ == '__main__':
    with open("odia_corpus.txt", "r", encoding="utf-8") as f:
        raw_text = f.read()
    
    #print (raw_text)   
    print (len(raw_text)) 
    result = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    result = [ item.strip() for item in result if item.strip() ]
    #print (result)   
    print (len(result))
    all_words = sorted(set(result))
    #print (all_words)
    print (len(all_words))
    vocab_size = len(all_words)
    #vocab = {token:integer for integer, token in enumerate(all_words)}
    
    all_tokens = sorted(list(set(all_words)))
    all_tokens.extend(["<|endoftext|>", "<|unk|>"])
    vocab = {token:integer for integer, token in enumerate(all_tokens)}
    print(len(vocab.items()))
    #print (vocab)
    tokenizer = SimpleTokenizerV1(vocab)
    for i, item in enumerate(list(vocab.items())[:1155]):
        print(item)
        
   