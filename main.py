
import json





def  list_all_Videos(videos):
    print("\n")
    print("*"*70)
    for index,video in enumerate(videos,start=1):
        print(f"{index}. Name: {video['name'] }, Duration: {video['time']}")
    print("\n")
    print("*"*70)
def add_video(videos):
    name=input("Enter video name :")
    time=input("Enter video time :")
    videos.append({"name":name,"time":time})
    save_data_helper(videos)

def update_video(videos):
    list_all_Videos(videos)
    index=int(input("Enter the number of video to be update: "))
    if 1<=index<=len(videos):
        name=input("Enter the video name :")
        time=input("Enter the duration of video :")
        videos[index-1]={'name':name,'time':time}
        save_data_helper(videos)
    else:
        print("Invalid input")    

def delete_video(videos):
    list_all_Videos(videos)
    index=int(input("Enter number of video to be deleted :"))
    if 1<=index<=len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid input")
def load_data():
    try:
        with open("youtube.txt","r") as file:

            test= json.load(file)
            print(type(test))
            return test
    except FileNotFoundError:
        return []   



def save_data_helper(videos):
    with open("youtube.txt","w") as file:
        return json.dump(videos,file)





def main():
    videos=load_data()
   
    while True:
        print("\n Youtube Manager | Choose an option")
        print("1. List all videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit the app")

        choice=input("Enter a choice :")


        match choice:
            case '1':
                list_all_Videos(videos)
            
            case '2':
                add_video(videos)

            case '3':
                update_video(videos)

            case '4':
                delete_video(videos)

            case '5':
                break
        
        

if __name__=="__main__":
    main()