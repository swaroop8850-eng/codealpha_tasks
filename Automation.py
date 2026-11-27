
import os
import shutil

base_folder = os.path.dirname(os.path.abspath(__file__))

source_folder = os.path.join(base_folder, "source_images")
destination_folder = os.path.join(base_folder, "jpg_images")

if not os.path.exists(source_folder):

    print("Source folder does not exist!")
    print("Please create a folder named source_images.")
    
else:

    os.makedirs(destination_folder, exist_ok=True)

    moved_count = 0

    print("===================================")
    print("       JPG FILE ORGANIZER")
    print("===================================")

    print("\nStarting file organization...\n")

    for filename in os.listdir(source_folder):

        source_path = os.path.join(source_folder, filename)

        if os.path.isfile(source_path) and filename.lower().endswith(".jpg"):

            destination_path = os.path.join(
                destination_folder,
                filename
            )

            if os.path.exists(destination_path):
                print("Skipped:", filename, "(already exists)")
                continue

            shutil.move(source_path, destination_path)

            print("Moved:", filename)

            moved_count += 1

    print("\n===================================")
    print("       AUTOMATION COMPLETED!")
    print("===================================")

    print("Total JPG files moved:", moved_count)

    print("Files saved in:", destination_folder)
