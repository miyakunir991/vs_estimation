from datasets import load_dataset,Audio
from pathlib import Path

#loading data
dataset = load_dataset(
    "Cnam-LMSSC/vibravox-test",
    "speech_clean",
    split = "train",
    streaming = True
)

#disable automatic decoding of audio data
for column in dataset.features:
    if column.startswith("audio"):
        dataset = dataset.cast_column(
            column,Audio(decode = False)
            )

#retrieve the first utterance
sample = next(iter(dataset))
print("sample_type: ",type(sample))
print(sample.keys())
print(sample["audio.headset_microphone"].keys())

#determining the sace location
speaker_id = sample["speaker_id"]
sentence_id = sample["sentence_id"]

print("speaker_id: ",speaker_id,type(speaker_id))
print("sentence_id: ",sentence_id,type(sentence_id))

save_dir = Path("data/vibrabox")/speaker_id/str(sentence_id)
save_dir.mkdir(parents=True, exist_ok=True)

#save each audio data as a wav file
for column in sample:
    if column.startswith("audio"):
        sensor_name = column.removeprefix("audio.")
        save_path = save_dir / f"{sensor_name}.wav"

        audio_bytes = sample[column]["bytes"]
        save_path.write_bytes(audio_bytes)

        print("saved: ",save_path)
        




