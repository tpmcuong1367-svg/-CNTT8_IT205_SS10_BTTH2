playlist = []

while True:
    print("\n========================================")
    print("   HE THONG QUAN LY DANH SACH PHAT NHAC   ")
    print("========================================")
    print("1. Them bai hat vao danh sach phat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat khoi danh sach")
    print("4. Sap xep va Trich xuat danh sach")
    print("5. Thoat chuong trinh")
    print("========================================")

    choice_input = input("Nhap lua chon cua ban (1-5): ")
    
    if choice_input.isdigit() == False:
        print("-> Loi: Lua chon khong hop le, vui long nhap so nguyen!")
        continue
        
    choice = int(choice_input)

    if choice == 1:
        song_name = input("Nhap ten bai hat muon them: ")
        if song_name == "":
            print("-> Loi: Ten bai hat khong duoc de trong!")
            continue

        print("\n--- Cach thuc them bai hat ---")
        print("1. Them vao cuoi danh sach")
        print("2. Chen vao vi tri cu the")
        
        add_choice_input = input("Nhap lua chon cua ban (1-2): ")
        if add_choice_input.isdigit() == False:
            print("-> Loi: Lua chon khong hop le, vui long nhap so nguyen!")
            continue
        add_choice = int(add_choice_input)

        if add_choice == 1:
            playlist.append(song_name)
            print("-> Thanh cong: Da them bai hat vao cuoi danh sach.")
            print("So luong bai hat hien tai:", len(playlist))

        elif add_choice == 2:
            pos_input = input("Nhap vi tri muon chen: ")
            if pos_input.isdigit() == False:
                print("-> Loi: Vi tri phai la so nguyen!")
                continue
            position = int(pos_input)

            if position < 1 or position > len(playlist) + 1:
                print("-> Loi: Vi tri khong hop le.")
            else:
                playlist.insert(position - 1, song_name)
                print("-> Thanh cong: Da chen bai hat vao vi tri vua chon.")
                print("So luong bai hat hien tai:", len(playlist))
        else:
            print("-> Loi: Lua chon sub-menu khong hop le!")

    elif choice == 2 or choice == 3 or choice == 4:
        if len(playlist) == 0:
            print("-> Thong bao: Danh sach phat hien dang trong!")
            continue

        if choice == 2:
            print("\n--- DANH SACH PHAT HIEN TAI ---")
            stt = 1
            for song in playlist:
                print(stt, ".", song)
                stt = stt + 1
            print("------------------------------")

        elif choice == 3:
            print("\n--- Cach thuc xoa bai hat ---")
            print("1. Xoa theo ten bai hat")
            print("2. Xoa theo vi tri (STT)")
            
            del_choice_input = input("Nhap lua chon cua ban (1-2): ")
            if del_choice_input.isdigit() == False:
                print("-> Loi: Lua chon khong hop le, vui long nhap so nguyen!")
                continue
            delete_choice = int(del_choice_input)

            if delete_choice == 1:
                remove_name = input("Nhap chinh xac ten bai hat muon xoa: ")
                
                found = False
                for song in playlist:
                    if song == remove_name:
                        found = True
                        break
                        
                if found == True:
                    playlist.remove(remove_name)
                    print("-> Thong bao: Da xoa bai hat khoi danh sach.")
                else:
                    print("-> Thong bao: Khong tim thay bai hat trong danh sach phat.")

            elif delete_choice == 2:
                pos_del_input = input("Nhap vi tri bai hat muon xoa: ")
                if pos_del_input.isdigit() == False:
                    print("-> Loi: Vi tri phai la so nguyen!")
                    continue
                position_to_remove = int(pos_del_input)

                if position_to_remove < 1 or position_to_remove > len(playlist):
                    print("-> Loi: Vi tri khong hop le.")
                else:
                    removed_song = playlist.pop(position_to_remove - 1)
                    print("-> Thong bao: Da xoa bai hat khoi danh sach.")
            else:
                print("-> Loi: Lua chon sub-menu khong hop le!")

        elif choice == 4:
            print("\n--- Tuy chon Sap xep / Trich xuat ---")
            print("1. Sap xep danh sach theo bang chu cai (A-Z)")
            print("2. Nghe thu 3 bai hat dau tien")
            
            sub4_input = input("Nhap lua chon cua ban (1-2): ")
            if sub4_input.isdigit() == False:
                print("-> Loi: Lua chon khong hop le, vui long nhap so nguyen!")
                continue
            sub_choice_4 = int(sub4_input)

            if sub_choice_4 == 1:
                playlist.sort()
                print("-> Thanh cong: Danh sach phat da duoc sap xep theo thu tu A-Z.")
            
            elif sub_choice_4 == 2:
                print("\n--- NGHE THU 3 BAI HAT DAU TIEN ---")
                gioi_han = 3
                if len(playlist) < 3:
                    gioi_han = len(playlist)
                    
                for i in range(gioi_han):
                    print("Nghe thu", i + 1, ":", playlist[i])
            else:
                print("-> Loi: Lua chon sub-menu khong hop le!")

    elif choice == 5:
        print("\n-> Cam on ban da su dung dich vu. Tam biet!")
        break

    else:
        print("-> Loi: So nhap vao phai nam trong pham vi tu 1 den 5!")