import math
import time

def hex_fg(hex:str)->str:
    hex=hex.lstrip("#")
    r,g,b=(int(hex[i:i+2],16) for i in (0,2,4))
    return f"\033[38;2;{r};{g};{b}m"

RESET="\033[0m"
CLEAR="\033[2J"

width=36
print(CLEAR+"\033[?25l",end="",flush=True)

try:
    frame=0
    while True:
        pos=int((math.sin(frame*0.015)+1)/2*(width-1))
        bar=["-"]*width
        bar[pos]=f"{hex_fg("#38BDF8")}*{RESET}"

        output = (
            "\033[H"
            f"{hex_fg("#FACC15")}Hej{RESET}    FRAME={frame}\n[{"".join(bar)}]\n"
        )
        print(output,end="",flush=True)
        frame+=1
        time.sleep((1/60))
except KeyboardInterrupt:
    print(f"\n{hex_fg("#34D399")}Farvel{RESET}")
finally:
    print("\033[?25h" + RESET,end="",flush=True)

