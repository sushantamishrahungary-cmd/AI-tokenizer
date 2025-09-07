import re
import os

class SimpleTokenizerV2:
    def __init__(self, vocab, unk_token="<UNK>"):
        self.str_to_int = vocab
        self.int_to_str = {i: s for s, i in vocab.items()}
        self.unk_token = unk_token
        if unk_token not in self.str_to_int:
            # reserve 0 for UNK
            self.str_to_int[unk_token] = 0
            self.int_to_str[0] = unk_token

    def encode(self, text):
        # Normalize text (lowercase, strip spaces)
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text.lower())
        preprocessed = [item.strip() for item in preprocessed if item.strip()]

        ids = []
        for s in preprocessed:
            if s in self.str_to_int:
                ids.append(self.str_to_int[s])
            else:
                # Fallback: break word into characters
                ids.extend([self.str_to_int.get(ch, self.str_to_int[self.unk_token]) for ch in s])
        return ids

    def decode(self, ids):
        tokens = [self.int_to_str.get(i, self.unk_token) for i in ids]
        text = " ".join(tokens)
        # clean up spaces before punctuation
        text = re.sub(r"\s+([,.?!)])", r"\1", text)
        text = re.sub(r"\(\s+", "(", text)
        return text
    
if __name__ == '__main__':
    with open("raw_dataset.txt", "r", encoding="utf-8") as f:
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
    vocab = {token:integer for integer, token in enumerate(all_words)}
    #print (vocab)
    tokenizer = SimpleTokenizerV2(vocab)
    print(tokenizer.decode(tokenizer.encode("Hello my name is Sushanta")))
    
    