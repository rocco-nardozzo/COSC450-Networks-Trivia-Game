#Rocco Nardozzo
#Network Trivia Game Server
#COSC 450 Final

import sys
import socket
import threading
import time
from queue import Queue, Empty

MAX_PLAYERS = 10
ANSWER_TIMEOUT = 60.0
PICK_TIMEOUT = 30.0

OSI_CATEGORIES = [
    "Physical", "Data Link", "Network", "Transport", "Session", "Presentation", "Application",]

#Question point values
VALUES = [100, 200, 300, 400]
QUESTIONS = {}

#add each question that will be on board to QUESTIONS
def add_question(cat, value, question, options, answer):
    QUESTIONS[(cat.lower(), value)] = {
        "category": cat,
        "value": value,
        "question": question,
        "options": options,
        "answer": answer.upper(),
        "taken": False,
    }

# Physical Questions
add_question("Physical", 100,
    "What is the main purpose of the Physical layer?",
    ["A) Determine best path for data through the network",
     "B) Transmit raw bits over a physical medium",
     "C) Provide reliable end-to-end communication",
     "D) Manages error detection and flow control"],
    "B")

add_question("Physical", 200,
    "What is found in the Physical layer?",
    ["A) Routers",
     "B) IP addresses",
     "C) Cables",
     "D) HTTP Protocol"],
    "C")

add_question("Physical", 300,
    "Which is a common threat to the Physical layer?",
    ["A) IP spoofing",
     "B) Cable cutting",
     "C) SYN flooding",
     "D) SQL injection"],
    "B")

add_question("Physical", 400,
    "Which analogy represents the physical layer?",
    ["A) Street signs showing directions",
     "B) Addresses shown from houses",
     "C) Roads which cars travel on",
     "D) The GPS finding the best route"],
    "C")

# Data Link questions
add_question("Data Link", 100,
    "What is the main purpose of the Data Link layer?",
    ["A) Converts analog signals to digital signals",
     "B) Handle the logical addressing of routers",
     "C) Provide node-to-node frame delivery",
     "D) Encrypt data throughout the network"],
    "C")

add_question("Data Link", 200,
    "What can be found in the Data Link Layer?",
    ["A) MAC addresses",
     "B) TCP Ports",
     "C) Wireless Signals",
     "D) SMTP Protocol"],
    "A")

add_question("Data Link", 300,
    "What is a common threat to the Data Link layer?",
    ["A) DNS Cache poisoning",
     "B) MAC address spoofing",
     "C) Compromised password",
     "D) Session hijacking"],
    "B")

add_question("Data Link", 400,
    "What is analogous with the Data Link layer?",
    ["A) Stop signs and traffic lights controlling the cars on the street",
     "B) Choosing which exit to take on the highway",
     "C) Mailing a letter across the country",
     "D) A package being delivered"],
    "A")

# Network questions
add_question("Network", 100,
    "What is the primary purpose of the Network layer?",
    ["A) Provide checkpoints for sessions",
     "B) Handles routing and logical addressing across networks",
     "C) Format the data into something readable",
     "D) Maintain physical connections"],
    "B")

add_question("Network", 200,
    "What is found in the Network layer?",
    ["A) MAC frames",
     "B) TLS encryption",
     "C) DNS",
     "D) IP packets"],
    "D")

add_question("Network", 300,
    "What is a common threat to the Network layer?",
    ["A) Port scanning",
     "B) Session hijacking",
     "C) Buffer overflow",
     "D) IP spoofing"],
    "D")

add_question("Network", 400,
    "Which analogy describes the network layer?",
    ["A) A road being paved",
     "B) A mailbox storing letters",
     "C) A postal service selecting the route to deliver mail",
     "D) Following traffic lights at an intersection"],
    "C")

# Transport questions
add_question("Transport", 100,
    "What is the main purpose of the Transport layer?",
    ["A) Manage device-to-device MAC addressing",
     "B) Translate file formats",
     "C) Resolve domain names",
     "D) Provide end-to-end communication and reliability"],
    "D")

add_question("Transport", 200,
    "What can be found in the transport layer?",
    ["A) TCP protocol",
     "B) MAC tables",
     "C) Ethernet frames",
     "D) Routers"],
    "A")

add_question("Transport", 300,
    "What is a common threat to the Transport layer?",
    ["A) ARP spoofing",
     "B) Social engineering attack",
     "C) TCP SYN flooding",
     "D) Rogue DHCP server"],
    "C")

add_question("Transport", 400,
    "Which is analogous to the transport layer?",
    ["A) A worker organizing the shelves at a store",
     "B) A city planner laying out new streets",
     "C) An address number on a building",
     "D) A delivery truck ensuring all packages reach correct house"],
    "D")

# Session questions
add_question("Session", 100,
    "What is the primary purpose of the Session layer?",
    ["A) Establish and manage communication sessions between devices",
     "B) Compress and encrypt data throughout communication",
     "C) Route data across different networks",
     "D) Control signal voltages"],
    "A")

add_question("Session", 200,
    "What is found in the session layer?",
    ["A) TCP segments",
     "B) IP routing",
     "C) Session checkpoints",
     "D) Cables"],
    "C")

add_question("Session", 300,
    "What is a common threat to the session layer?",
    ["A) Session hijacking",
     "B) DNS poisoning",
     "C) SSL certificate forging",
     "D) Cable tampering"],
    "A")

add_question("Session", 400,
    "What is an analogy to the session layer?",
    ["A) Translating a document into another language",
     "B) A meeting host moderating the conversation",
     "C) A driver following the GPS",
     "D) A lock on a mailbox to secure the letters"],
    "B")

# Presentation questions
add_question("Presentation", 100,
    "What is the primary purpose of the Presentation layer?",
    ["A) Manage end-user applications",
     "B) Provide logic for correct path selection",
     "C) Translate, compress, and encrypt data",
     "D) Handle segmentation throughout the networks"],
    "C")

add_question("Presentation", 200,
    "What is found in the presentation layer?",
    ["A) Port numbers",
     "B) Data compression",
     "C) HTTP protocol",
     "D) Routing table"],
    "B")

add_question("Presentation", 300,
    "What is a common threat to the presentation layer?",
    ["A) MAC flooding",
     "B) Breaking encryption",
     "C) TCP SYN flooding",
     "D) IP fragmentation attacks"],
    "B")

add_question("Presentation", 400,
    "What is an analogy for the presentation layer?",
    ["A) A translator converting a document into a different language",
     "B) Sending a letter through the mail",
     "C) A road that is connecting two separate neighborhoods",
     "D) A shipping label that is taped onto a package"],
    "A")

# Application questions
add_question("Application", 100,
    "What is the main purpose of the Application layer?",
    ["A) Provide services directly to end-user applications",
     "B) Manage electrical signaling",
     "C) Handle decisions regarding routing",
     "D) Provide error correction at the frame level"],
    "A")

add_question("Application", 200,
    "What can be found in the application layer?",
    ["A) UDP",
     "B) Fibers",
     "C) HTTP",
     "D) Encryption"],
    "C")

add_question("Application", 300,
    "What is a common threat to the application layer?",
    ["A) Cable eavesdropping",
     "B) IP spoofing",
     "C) SQL Injection",
     "D) MAC flooding"],
    "C")

add_question("Application", 400,
    "What is analogous to the application layer?",
    ["A) The mail man delivering a package",
     "B) The address printed on the envelope",
     "C) The mailbox where you find and send letters",
     "D) The truck that sorts all of the mail"],
    "C")

#protects the global client list containing all the players connected so only one change can be made at once
clients_lock = threading.Lock()
clients = []

#queue where all incoming commands will go
incoming = Queue()

game_started = threading.Event()
game_lock = threading.Lock()
question_active = threading.Lock()
questions_remaining = 0  

#Sets time intervals that determine how many points each player gets
def score_by_elapsed(value, elapsed):
    if elapsed <= 12:
        scale = 1.0
    elif elapsed <= 30:
        scale = 0.75
    elif elapsed <= 45:
        scale = 0.5
    elif elapsed <= 60:
        scale = 0.25
    else:
        scale = 0.0
    return int(round(value * scale))

class Player:
    def __init__(self, sock, addr):
        self.sock = sock
        self.addr = addr
        self.name = None
        self.score = 0
        self.alive = True
        self.lock = threading.Lock()
        self.msg_start = time.time()
        self.msg_count = 0

    #only allows a client to send 5 messages a second
    #prevents spamming 
    def prevent_spam(self):
        now = time.time()

        if now - self.msg_start >= 1.0:
            self.msg_start = now
            self.msg_count = 0

        if self.msg_count > 5:
            return False

        self.msg_count += 1
        return True

    #sends text to client
    def sendline(self, text):
        if not self.alive:
            return
        try:
            with self.lock:
                self.sock.sendall((text + "\n").encode("utf-8"))
        except Exception:
            self.alive = False

    #closes a players connection to server
    def close(self):
        self.alive = False
        try:
            self.sock.close()
        except Exception:
            pass

#sends message to all connected players
#skips sending to any "excluded" players
def broadcast(text, exclude=None):
    with clients_lock:
        for x in clients:
            if not x.alive:
                continue
            if exclude is not None and x is exclude:
                continue
            x.sendline(text)

#send the updated question board and score board to all players
def send_board_and_scores(info=None):
    with clients_lock:
        board_lines = []
        #for each category of questions, mark if each point value has been chosen already
        #format in string separated by "|" to make it easy to send
        for cat in OSI_CATEGORIES:
            row = []
            for val in VALUES:
                q = QUESTIONS.get((cat.lower(), val))
                taken = "TAKEN" if q and q["taken"] else "OPEN"
                row.append(f"{val}:{taken}")
            board_lines.append(f"ROW {cat} " + " | ".join(row))

        #list scores for every active player in game
        score_lines = []
        for x in clients:
            if x.alive and x.name:
                score_lines.append(f"PLAYER {x.name}: SCORE {x.score}")

    broadcast("BOARD_START")
    for line in board_lines:
        broadcast(line)
    broadcast("BOARD_END")
    broadcast("SCORES")
    for line in score_lines:
        broadcast(line)
    if info:
        broadcast("INFO " + info)

#handles each connection from a client and reads messages from them
def client_reader(player):
    buffer = ""

    player.sendline("WELCOME! Please enter your name and wait for admin to start game")

    while player.alive:
        try:
            data = player.sock.recv(4096)
            if not data:
                break
            buffer += data.decode("utf-8", errors="ignore")
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                line = line.strip()
                #call prevent_spam to reduce spam from clients
                if line:
                    if not player.prevent_spam():
                        continue
                #place the commands in the queue
                incoming.put((player, line))
        except Exception:
            break

    #close connection if client is not alive in the game
    player.alive = False
    incoming.put((player, "LEAVE"))
    try:
        player.close()
    except:
        pass

#allows server admin to start game and see which players are connected
def admin_console():
    print("Admin console: Enter 'start' to start game and 'status' to see list of players.")
    while True:
        try:
            cmd = sys.stdin.readline()
            if not cmd:
                break
            cmd = cmd.strip().lower()
            if cmd == "start":
                with clients_lock:
                    named_players = [p for p in clients if p.name and p.alive]
                    if not named_players:
                        print("No players have joined yet. Cannot start game.")
                        continue
                if game_started.is_set():
                    print("The game already started.")
                else:
                    print("Now starting the game.")

                    #sets all player's scores to 0 when game first starts and send the board and scoreboard
                    for x in clients:
                        if x.alive and x.name:
                            x.score = 0

                    send_board_and_scores()
                    broadcast("INFO The game has started! Get ready!\n.")
                    game_started.set()

                    #sets the first player to join as having first pick
                    with clients_lock:
                        active_players = [p for p in clients if p.alive and p.name]
                    if active_players:
                        first_chooser = active_players[0]
                        try:
                            first_chooser.sendline("INFO It is now your turn to pick a question. Use: <category> <value>")
                            broadcast(f"INFO Waiting for {first_chooser.name} to choose a question...", exclude=first_chooser)
                        except Exception:
                            pass
            #prints all players connected        
            elif cmd == "status":
                with clients_lock:
                    print(f"Players ({len(clients)}):")
                    for x in clients:
                        print(f" - {x.name or '(no name)'} addr={x.addr} score={x.score} alive={x.alive}")
            else:
                print("Possible inputs: start, status")
        except Exception as e:
            print("Admin console error:", e)

#remove player by marking them as not alive and closing connection
def remove_player(player):
    with clients_lock:
        if player in clients:
            player_left = clients.index(player)
        else:
            player_left = None
        if player_left is not None:
            clients.remove(player)

        active_players = [x for x in clients if x.alive and x.name]
    try:
        player.close()
    except:
        pass
    
    broadcast(f"INFO Player {player.name or player.addr} left game.")

    #handle whose turn is up after player left
    if game_started.is_set() and player_left is not None and active_players and not question_active.locked():
        next_chooser = active_players[0]
        next_chooser.sendline(
            "INFO It is now your turn to pick a question. Use: <category> <value>"
        )
        broadcast(
            f"INFO Waiting for {next_chooser.name} to choose a question...", exclude=next_chooser
        )

#reads and handles commands from client
def command_reader():
    global questions_remaining

    #sets everything when game first starts to correct values
    while True:
        questions_remaining = len(QUESTIONS)
        for q in QUESTIONS.values():
            q["taken"] = False
        chooser_index = 0
        
        print("Waiting for players to join and admin to start game")

        while True:
            with clients_lock:
                active_players = [x for x in clients if x.alive and x.name]
            if game_started.is_set() and (questions_remaining <= 0 or not active_players):
                break
            try:
                player, raw = incoming.get(timeout=1)
            except Empty:
                continue

            parts = raw.strip().split()
            if not parts:
                continue
            cmd = parts[0].upper()

            #hadnles commands that start with JOIN from client
            if cmd == "JOIN":
                with game_lock:
                    #prevents players from joining if game has already started
                    if game_started.is_set():
                        player.sendline("ERROR You cannot join after the game has started")
                        continue
                #gets name even if there are spaces
                name = " ".join(parts[1:]).strip()[:50]
                #players must send their name to be an active player
                if not name:
                    player.sendline("ERROR Must join by typing in name")
                    continue
                #add players to the clients list and send each player that rules
                with clients_lock:
                    if player not in clients:
                        clients.append(player)
                    player.name = name
                broadcast(f"INFO {player.name} has joined the game")

                player.sendline(f"INFO \nThanks for joining {player.name}!")
                player.sendline(f"INFO During the game, you will take turns picking a question from the board that all players will answer")
                player.sendline(f"INFO Answer fast! The faster you answer, the more points you get")
                player.sendline(f"INFO The player with the most points after all questions are asked will win!")
                player.sendline(f"INFO   ")
                continue

            #remove player if command from client is leave
            if cmd == "LEAVE":
                remove_player(player)
                continue

            #sends board and scores if command from client is status
            if cmd == "STATUS":
                send_board_and_scores("Status requested")
                continue

            if not game_started.is_set():
                continue  

            #handles when command from client is pick
            if cmd == "PICK":
                with clients_lock:
                    active_players = [x for x in clients if x.alive and x.name]
                    #no active players
                    if not active_players:
                        player.sendline("ERROR No players available.")
                        continue
                #decides whose turn is next
                with clients_lock:
                    chooser_list = active_players
                chooser = chooser_list[chooser_index % len(chooser_list)]

                #handles errors in picking questions
                if player != chooser:
                    player.sendline("ERROR It is not your turn to pick question")
                    continue

                if len(parts) < 3:
                    player.sendline("ERROR To pick question, follow format: <category> <value>")
                    continue

                #gets the category even if there is a space
                cat = " ".join(parts[1:-1])
                try:
                    val = int(parts[-1])
                except:
                    player.sendline("ERROR Value must be a number. Try again")
                    continue

                valid_cat = None
                for c in OSI_CATEGORIES:
                    if c.lower() == cat.lower():
                        valid_cat = c
                        break
                if not valid_cat:
                    player.sendline(f"ERROR Category '{cat}' is not valid. Try again")
                    continue

                key = (valid_cat.lower(), val)
                if key not in QUESTIONS:
                    player.sendline(f"ERROR No question for {valid_cat} {val}. Try again")
                    continue

                q = QUESTIONS[key]

                with game_lock:
                    if q["taken"]:
                        player.sendline("ERROR That question has already been picked. Try again")
                        continue
                    q["taken"] = True
                    questions_remaining -= 1

                #creates a string of the question separated by "|" to be sent to clietn easily
                with question_active: 
                    question_line = (
                        f"QUESTION {q['category']} {q['value']} | {q['question']} | "
                        + " | ".join(q["options"])
                    )
                    broadcast(question_line)
                    broadcast(f"INFO You have {int(ANSWER_TIMEOUT)} seconds to answer by typing the correct letter")

                    answers = {}
                    q_start = time.time()
                    limit = q_start + ANSWER_TIMEOUT #60 seconds

                    #allows each answer loop to be 60 seconds
                    while time.time() < limit:
                        with clients_lock:
                            current_alive = [x for x in clients if x.alive]
                            if not current_alive:  
                                break
                            #end round early if all active players answer
                            if all((x in answers) or not x.alive for x in current_alive):
                                break

                        try:
                            p2, raw2 = incoming.get(timeout=0.5)
                        except Empty:
                            with clients_lock:
                                if not any(x.alive for x in clients):
                                    break
                            continue

                        parts2 = raw2.strip().split()
                        if not parts2:
                            continue
                        cmd2 = parts2[0].upper()

                        #handle if command from client is answer
                        if cmd2 == "ANSWER":
                            #error handling
                            if p2.name is None:
                                p2.sendline("ERROR You must first JOIN the game")
                                continue
                            if not p2.alive:
                                continue
                            with clients_lock:
                                current_alive = [x for x in clients if x.alive]
                            if p2 in answers:
                                p2.sendline("ERROR You already answered")
                                continue
                            if len(parts2) < 2:
                                p2.sendline("ERROR ANSWER <letter>")
                                continue

                            letter = parts2[1].upper()
                            if letter not in ("A", "B", "C", "D"):
                                p2.sendline("ERROR Answer must be A, B, C, or D. Try again")
                                continue

                            #for answer from player, store their letter choice and their time
                            elapsed = time.time() - q_start
                            answers[p2] = (letter, elapsed)
                            p2.sendline("OK Answer successfully submitted - waiting for round to end")

                            if all((x in answers) or not x.alive for x in current_alive):
                                break
                            continue

                        #error handling and basic command handling
                        elif cmd2 == "JOIN":
                            p2.sendline("ERROR You cannot join during an active question")
                            continue

                        elif cmd2 == "LEAVE":
                            remove_player(p2)
                            continue

                        elif cmd2 == "STATUS":
                            send_board_and_scores("Status requested")
                            continue

                        else:
                            continue

                broadcast("INFO Question is over. Results will be announced\n")
                correct = q["answer"]

                #creates a "snapshot" for each player, storing information about them and their answers
                with clients_lock:
                    snapshot = [x for x in clients if x.alive]

                results = []
                for x in snapshot:
                    entry = {
                        "name": x.name,
                        "answered": False,
                        "correct": False,
                        "points": 0,
                        "answer": "-"
                    }
                    #calculate points for each answer
                    if x in answers:
                        letter, elapsed = answers[x]
                        entry["answered"] = True
                        entry["answer"] = letter
                        pts = score_by_elapsed(q["value"], elapsed)

                        points_earned = 0
                        if letter == correct:
                            points_earned = pts
                            entry["correct"] = True
                            entry["points"] = pts
                            x.score += pts
                        
                        x.sendline(f"RESULT Answer={letter} Time={int(elapsed)}s Points={points_earned}")
                    else:
                        x.sendline("RESULT Answer=None Time=None Points=0")
    
                    results.append(entry)

                #send what each player answered and how many points received
                broadcast(f"SUMMARY Correct answer is {correct}")
                for r in results:
                    broadcast(
                        f"SUMMARY {r['name']}: Answer={r['answer']}, Correct={r['correct']}, Points={r['points']}"
                    )

                send_board_and_scores("")

                #update whose turn it is
                chooser_index += 1
                with clients_lock:
                    active_players = [x for x in clients if x.alive and x.name]

                if questions_remaining > 0 and active_players:
                    next_chooser = active_players[chooser_index % len(active_players)]
                    next_chooser.sendline("INFO It is now your turn to pick a question. Use: <category> <value>")
                    broadcast(f"INFO Waiting for {next_chooser.name} to choose a question...", exclude=next_chooser)

        broadcast("INFO ")
        broadcast("The game has ended. Final Results:")

        #send the final scoreboard sorted by number of points
        with clients_lock:
            standings = sorted([p for p in clients if p.name and p.alive], key=lambda x: x.score, reverse=True)

        for i, x in enumerate(standings, 1):
            broadcast(f"{i}. {x.name}: SCORE {x.score}")
        broadcast("\n")
        
        #declare player with most points the winner and end current game
        if standings:
            winner = standings[0]
            broadcast("INFO \n")
            broadcast(f"{winner.name} wins with {winner.score} points!")
            broadcast("INFO \nThanks for playing! Stay connected to play again")

        print("Game finished. No more players or all questions answered. Server continues running.")
        game_started.clear()

#verification code client must send right away
VERIFICATION = "COSC450"

#accepts now connections from clients
def accept_loop(host, port):
    #creates a socket using TCP and allow the address to be reused
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen()
    print(f"Server listening on {host}:{port}")

    #start one tread for the admin of server, and one for reading commands from clients
    threading.Thread(target=admin_console, daemon=True).start()
    threading.Thread(target=command_reader, daemon=True).start()

    try:
        while True:
            conn, addr = s.accept()
            #line taken from "Poisoned Chocolate" class server
            conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)

            #receive the verification code from client
            try:
                #give client 5 seconds to send code
                conn.settimeout(5.0) 
                buf = ""
                while "\n" not in buf:
                    data = conn.recv(4096)
                    if not data:
                        break
                    buf += data.decode("utf-8", errors="ignore")
                conn.settimeout(None)

                #no verification was sent so close connection
                if "\n" not in buf:
                    print(f"Verification failed from {addr} and was disconnected")
                    conn.sendall(b"ERROR Missing verification. Disconnecting.\n")
                    conn.close()
                    continue

                line, rest = buf.split("\n", 1)
                line = line.strip()

                #ensure verification code matches what is expected "COSC450"
                if line != VERIFICATION:
                    print(f"Verification failed from {addr} and was disconnected")
                    conn.sendall(b"ERROR Invalid verification. Disconnecting.\n")
                    conn.close()
                    continue

                print(f"Verification successful")

            except Exception:
                try:
                    conn.sendall(b"ERROR Verification failed. Disconnecting.\n")
                except Exception:
                    pass
                conn.close()
                continue

            #send errors and close connections if game started or is full
            with clients_lock:
                if game_started.is_set():
                    conn.sendall(b"ERROR A game is already in progress. Wait until the next round")
                    conn.close()
                    continue

                if len(clients) >= MAX_PLAYERS:
                    conn.sendall(b"ERROR Server full\n")
                    conn.close()
                    continue

                p = Player(conn, addr)
                clients.append(p)

            print(f"New connection from {addr}")
            threading.Thread(target=client_reader, args=(p,), daemon=True).start()

            time.sleep(0.05)

    except KeyboardInterrupt:
        print("Shutting down")
    finally:
        s.close()
        with clients_lock:
            for p in clients:
                p.close()

#code based off of main from the "Poisoned Chocolate" class game
def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <host> <port>")
        sys.exit(2)

    #set quetions remaining to number of questions
    global questions_remaining
    questions_remaining = len(QUESTIONS)

    host, port = sys.argv[1], int(sys.argv[2])
    accept_loop(host, port)

if __name__ == "__main__":
    main()