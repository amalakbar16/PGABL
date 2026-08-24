import os
import zipfile
import shutil

student_name = "MuhammadIkhlasulAmalAkbar"
folder_name = f"PGABL_{student_name}"
zip_name = f"{folder_name}.zip"

# Create folder
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# Files to copy
files_to_copy = [
    f"Fine-tuning_submission_PGABL_{student_name}.ipynb",
    f"GRPO_submission_PGABL_{student_name}.ipynb",
    f"RAG_submission_PGABL_{student_name}.ipynb",
    "link_huggingface.txt",
    "requirements.txt"
]

folders_to_copy = [
    "Knowledge RAG"
]

# Copy files
for f in files_to_copy:
    if os.path.exists(f):
        shutil.copy(f, os.path.join(folder_name, f))
        print(f"Copied {f}")
    else:
        print(f"Warning: {f} not found!")

# Copy folders
for d in folders_to_copy:
    if os.path.exists(d):
        dest_dir = os.path.join(folder_name, d)
        if os.path.exists(dest_dir):
            shutil.rmtree(dest_dir)
        shutil.copytree(d, dest_dir)
        print(f"Copied folder {d}")
    else:
        print(f"Warning: {d} not found!")

# Zip the folder
print(f"Creating {zip_name}...")
shutil.make_archive(folder_name, 'zip', os.getcwd(), folder_name)

print(f"✅ Success! Submission file {zip_name} is ready.")
