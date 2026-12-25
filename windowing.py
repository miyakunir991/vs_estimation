import numpy as np
import soundfile as sf
from pathlib import Path

def window_split(data,SR,window_len,overlap):
    if (window_len <= 0) or (not(0 <= overlap < window_len)):
        raise ValueError("Invalid overlap or window length")
    N = len(data)
    shift_width = window_len - overlap
    window_num = max(0,(N-window_len)//shift_width + 1)
    # print("The number of windows is: ",window_num)
    new_data = np.empty((window_num,window_len),dtype = data.dtype)

    for i in range(window_num):
        splitted_data = data[i*shift_width:i*shift_width+window_len]
        # print(splitted_data,splitted_data.shape,type(splitted_data))
        new_data[i] = splitted_data
    
    print(new_data,new_data.shape,type(new_data))

    return new_data


if __name__ == "__main__":
    
    # data = np.arange(100)
    # print(data)
    # window_split(data,SR=10,window_len=4,overlap=2)

    file_path = Path("data/vibrabox/9uFUrr9Hg2/17419/forehead_accelerometer.wav")
    data,SR = sf.read(file_path)
    windows = window_split(data,SR,window_len=4800,overlap=2400) #100ms
    #check
    print(np.array_equal(windows[0, 2400:], windows[1, :2400]))






