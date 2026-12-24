import soundfile as sf
from pathlib import Path

def open_wav(file_path):
    data,SR = sf.read(file_path)
    
    print(data.shape,SR)

    return data,SR

def get_wav_list(sentence_path):
    wav_files = sorted(p.name for p in sentence_path.glob("*.wav"))
    return wav_files


def open_wav_indir(sentence_path):
    wav_files = get_wav_list(sentence_path)

    for i in range(len(wav_files)):
        data,SR = sf.read(sentence_path /wav_files[i])
        time_delta = len(data)/SR

        

    return None


    

if __name__ == "__main__":
    file_path = Path("data/vibrabox/9uFUrr9Hg2/17419/forehead_accelerometer.wav")
    open_wav(file_path)

    folder = Path("data/vibrabox/9uFUrr9Hg2/17419")
    wav_files = sorted(p.name for p in folder.glob("*.wav"))
    # for i in range(len(wav_files)):
    #     print(wav_files[i],type(wav_files))

    sentence_path = Path("data/vibrabox/9uFUrr9Hg2/17419")
    open_wav_indir(sentence_path)



