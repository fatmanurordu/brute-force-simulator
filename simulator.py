import time

target_password = "1234"

password_list = ["1111", "123", "admin", "password", "qwerty", "letmein"]

attempt_count = 0
found = False

start_time = time.time()

log_file = open("attack_log.txt", "w")

for attempt in password_list:
    attempt_count += 1
    print(f"Trying password: {attempt}")
    log_file.write(f"Trying: {attempt}\n")

    time.sleep(0.5)

    if attempt == target_password:
        print("Password found!")
        log_file.write("Password found!\n")
        found = True
        break

if not found:
    print("Password not found in list.")
    log_file.write("Password not found.\n")

end_time = time.time()

duration = end_time - start_time

print(f"Total attempts: {attempt_count}")
print(f"Attack duration: {duration:.2f} seconds")

log_file.write(f"Total attempts: {attempt_count}\n")
log_file.write(f"Duration: {duration:.2f} seconds\n")

log_file.close()