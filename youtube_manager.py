
import json

# load data in .txt file
def load_data():
    try:
        with open('youtube.txt','r') as file:
            data=json.load(file)
            print(type(data))
            return data
    except (FileNotFoundError ,json.JSONDecodeError):
        return []

#  save data in youtube.txt
def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)



def list_all_videos(videos):
    print("\n")
    print("*" * 50)

    for index,video in enumerate(videos,start=1):
        print(f"{index}. {video['name']},Duration:{video['time']}")

    print("*" * 50)


def add_video(videos):
    name=input("Enter video name : ")
    time=input("Enter video time : ")
    videos.append({'name':name,'time':time})
    save_data_helper(videos)


def update_video(videos):
    list_all_videos(videos)
    index=int(input("Enter the video number to update : "))
    if 1<=index<=len(videos):
        name=input("Enter video name : ")
        time=input("Enter video time : ")
        videos[index-1]={'name':name,'time':time}
        save_data_helper(videos)
        print("Updated successfully")
    else:
        print("Invalid index updated")


def delete_video(videos):
    list_all_videos(videos)
    index=int(input("Enter the video number to be deleted : "))
    if 1<=index<=len(videos):
        del videos[index-1]
        save_data_helper(videos)
        print(f"Successfully deleted video : {index} ")
    else:
        print("Invalid video index")


def main():

    videos=load_data()

    while True:
        print("\n -----YOUTUBE MANAGER-----")
        print("1. List all youtube videos ")
        print("2. Add a youtube video ")
        print("3. Update a youtube video details ")
        print("4. Delete a youtube video ")
        print("5. Exit the app ")

        choice=input("Enter your choice : ")

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid choice")


if __name__=="__main__":
    main()
