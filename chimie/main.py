import pygame
import math
import asyncio

pygame.init()

# --- Screen & scaling ---
DESIGN_WIDTH, DESIGN_HEIGHT = 1920, 1080  # base design size
screen = pygame.display.set_mode((DESIGN_WIDTH, DESIGN_HEIGHT), pygame.RESIZABLE)
WIDTH, HEIGHT = screen.get_size()
scale = WIDTH / DESIGN_WIDTH

pygame.display.set_caption("Real Periodic Table — Atom Ionization Demo")
clock = pygame.time.Clock()

# --- Fonts ---
font_small = pygame.font.SysFont(None, int(20 * scale))
font_sym   = pygame.font.SysFont(None, int(30 * scale), bold=False)
font_stats = pygame.font.SysFont(None, int(33 * scale))
font_right = pygame.font.SysFont(None, int(27 * scale))
scale = 1.4  # 30% bigger
# --- master list of 118 elements (Z, symbol, mass) in order ---
MASTER = [
    {"Z":1,"symbol":"H","mass":1.008},
    {"Z":2,"symbol":"He","mass":4.0026},
    {"Z":3,"symbol":"Li","mass":6.94},
    {"Z":4,"symbol":"Be","mass":9.0122},
    {"Z":5,"symbol":"B","mass":10.81},
    {"Z":6,"symbol":"C","mass":12.011},
    {"Z":7,"symbol":"N","mass":14.007},
    {"Z":8,"symbol":"O","mass":15.999},
    {"Z":9,"symbol":"F","mass":18.998},
    {"Z":10,"symbol":"Ne","mass":20.180},
    {"Z":11,"symbol":"Na","mass":22.990},
    {"Z":12,"symbol":"Mg","mass":24.305},
    {"Z":13,"symbol":"Al","mass":26.982},
    {"Z":14,"symbol":"Si","mass":28.085},
    {"Z":15,"symbol":"P","mass":30.974},
    {"Z":16,"symbol":"S","mass":32.06},
    {"Z":17,"symbol":"Cl","mass":35.45},
    {"Z":18,"symbol":"Ar","mass":39.948},
    {"Z":19,"symbol":"K","mass":39.098},
    {"Z":20,"symbol":"Ca","mass":40.078},
    {"Z":21,"symbol":"Sc","mass":44.956},
    {"Z":22,"symbol":"Ti","mass":47.867},
    {"Z":23,"symbol":"V","mass":50.942},
    {"Z":24,"symbol":"Cr","mass":51.996},
    {"Z":25,"symbol":"Mn","mass":54.938},
    {"Z":26,"symbol":"Fe","mass":55.845},
    {"Z":27,"symbol":"Co","mass":58.933},
    {"Z":28,"symbol":"Ni","mass":58.693},
    {"Z":29,"symbol":"Cu","mass":63.546},
    {"Z":30,"symbol":"Zn","mass":65.38},
    {"Z":31,"symbol":"Ga","mass":69.723},
    {"Z":32,"symbol":"Ge","mass":72.630},
    {"Z":33,"symbol":"As","mass":74.922},
    {"Z":34,"symbol":"Se","mass":78.971},
    {"Z":35,"symbol":"Br","mass":79.904},
    {"Z":36,"symbol":"Kr","mass":83.798},
    {"Z":37,"symbol":"Rb","mass":85.468},
    {"Z":38,"symbol":"Sr","mass":87.62},
    {"Z":39,"symbol":"Y","mass":88.906},
    {"Z":40,"symbol":"Zr","mass":91.224},
    {"Z":41,"symbol":"Nb","mass":92.906},
    {"Z":42,"symbol":"Mo","mass":95.95},
    {"Z":43,"symbol":"Tc","mass":98.0},
    {"Z":44,"symbol":"Ru","mass":101.07},
    {"Z":45,"symbol":"Rh","mass":102.906},
    {"Z":46,"symbol":"Pd","mass":106.42},
    {"Z":47,"symbol":"Ag","mass":107.868},
    {"Z":48,"symbol":"Cd","mass":112.414},
    {"Z":49,"symbol":"In","mass":114.818},
    {"Z":50,"symbol":"Sn","mass":118.710},
    {"Z":51,"symbol":"Sb","mass":121.760},
    {"Z":52,"symbol":"Te","mass":127.60},
    {"Z":53,"symbol":"I","mass":126.904},
    {"Z":54,"symbol":"Xe","mass":131.293},
    {"Z":55,"symbol":"Cs","mass":132.905},
    {"Z":56,"symbol":"Ba","mass":137.327},
    {"Z":57,"symbol":"La","mass":138.905},
    {"Z":58,"symbol":"Ce","mass":140.116},
    {"Z":59,"symbol":"Pr","mass":140.908},
    {"Z":60,"symbol":"Nd","mass":144.242},
    {"Z":61,"symbol":"Pm","mass":145.0},
    {"Z":62,"symbol":"Sm","mass":150.36},
    {"Z":63,"symbol":"Eu","mass":151.964},
    {"Z":64,"symbol":"Gd","mass":157.25},
    {"Z":65,"symbol":"Tb","mass":158.925},
    {"Z":66,"symbol":"Dy","mass":162.50},
    {"Z":67,"symbol":"Ho","mass":164.930},
    {"Z":68,"symbol":"Er","mass":167.259},
    {"Z":69,"symbol":"Tm","mass":168.934},
    {"Z":70,"symbol":"Yb","mass":173.045},
    {"Z":71,"symbol":"Lu","mass":174.967},
    {"Z":72,"symbol":"Hf","mass":178.49},
    {"Z":73,"symbol":"Ta","mass":180.948},
    {"Z":74,"symbol":"W","mass":183.84},
    {"Z":75,"symbol":"Re","mass":186.207},
    {"Z":76,"symbol":"Os","mass":190.23},
    {"Z":77,"symbol":"Ir","mass":192.217},
    {"Z":78,"symbol":"Pt","mass":195.084},
    {"Z":79,"symbol":"Au","mass":196.967},
    {"Z":80,"symbol":"Hg","mass":200.592},
    {"Z":81,"symbol":"Tl","mass":204.383},
    {"Z":82,"symbol":"Pb","mass":207.2},
    {"Z":83,"symbol":"Bi","mass":208.980},
    {"Z":84,"symbol":"Po","mass":209.0},
    {"Z":85,"symbol":"At","mass":210.0},
    {"Z":86,"symbol":"Rn","mass":222.0},
    {"Z":87,"symbol":"Fr","mass":223.0},
    {"Z":88,"symbol":"Ra","mass":226.0},
    {"Z":89,"symbol":"Ac","mass":227.0},
    {"Z":90,"symbol":"Th","mass":232.038},
    {"Z":91,"symbol":"Pa","mass":231.035},
    {"Z":92,"symbol":"U","mass":238.029},
    {"Z":93,"symbol":"Np","mass":237.0},
    {"Z":94,"symbol":"Pu","mass":244.0},
    {"Z":95,"symbol":"Am","mass":243.0},
    {"Z":96,"symbol":"Cm","mass":247.0},
    {"Z":97,"symbol":"Bk","mass":247.0},
    {"Z":98,"symbol":"Cf","mass":251.0},
    {"Z":99,"symbol":"Es","mass":252.0},
    {"Z":100,"symbol":"Fm","mass":257.0},
    {"Z":101,"symbol":"Md","mass":258.0},
    {"Z":102,"symbol":"No","mass":259.0},
    {"Z":103,"symbol":"Lr","mass":262.0},
    {"Z":104,"symbol":"Rf","mass":267.0},
    {"Z":105,"symbol":"Db","mass":268.0},
    {"Z":106,"symbol":"Sg","mass":271.0},
    {"Z":107,"symbol":"Bh","mass":264.0},
    {"Z":108,"symbol":"Hs","mass":269.0},
    {"Z":109,"symbol":"Mt","mass":268.0},
    {"Z":110,"symbol":"Ds","mass":272.0},
    {"Z":111,"symbol":"Rg","mass":273.0},
    {"Z":112,"symbol":"Cn","mass":285.0},
    {"Z":113,"symbol":"Nh","mass":286.0},
    {"Z":114,"symbol":"Fl","mass":289.0},
    {"Z":115,"symbol":"Mc","mass":290.0},
    {"Z":116,"symbol":"Lv","mass":293.0},
    {"Z":117,"symbol":"Ts","mass":294.0},
    {"Z":118,"symbol":"Og","mass":294.0},
]

NOBLE_GASES = [2, 10, 18, 36, 54, 86, 118]
def electron_limits(Z):
    lower = max([ng for ng in NOBLE_GASES if ng <= Z], default=0)
    upper = min([ng for ng in NOBLE_GASES if ng >= Z], default=Z)
    return lower, upper
ISOTOPES = {
    "H": [1.008, 2.014, 3.016],        # H-1, H-2, H-3
    "C": [12.0, 13.003, 14.003],       # C-12, C-13, C-14
    "O": [15.995, 16.999, 17.999],     # O-16, O-17, O-18
    "Na": [22.990, 23.990],            # Na-23, Na-24
    "U": [238.029, 235.043, 234.040],  # U-238, U-235, U-234
    # ... add more if desired
}
def get_isotopes(symbol):
    return ISOTOPES.get(symbol, [MASTER[selected.Z-1]["mass"]])

# --- MAIN table mapping (Z -> period, group) ---
# Main table contains Z 1-57, 72-86, 87-89, 104-118; f-block are 58-71 (lanth) and 90-103 (actin)
PG = {}
# period 1
PG.update({1:(1,1), 2:(1,18)})
# period 2
for z, grp in zip(range(3,11), [1,2,13,14,15,16,17,18]):
    PG[z] = (2, grp)
# period 3
for z, grp in zip(range(11,19), [1,2,13,14,15,16,17,18]):
    PG[z] = (3, grp)
# period 4
for z, grp in zip(range(19,37), [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]):
    PG[z] = (4, grp)
# period 5
for z, grp in zip(range(37,55), [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]):
    PG[z] = (5, grp)
# period 6 main (57 = La at group 3; 58-71 lanth are f-block)
# 55 Cs,56 Ba,57 La
PG[55] = (6,1); PG[56] = (6,2); PG[57] = (6,3)
# then 72-86 fill groups 4..18
for z, grp in zip(range(72,87), range(4,19)):
    PG[z] = (6, grp)
# period 7 main: 87 Fr,88 Ra,89 Ac (group3)
PG[87] = (7,1); PG[88] = (7,2); PG[89] = (7,3)
# then 104-118 fill groups 4..18
for z, grp in zip(range(104,119), range(4,19)):
    PG[z] = (7, grp)

# lanthanides and actinides lists (f-block)
LANTHANIDES = [MASTER[z-1] for z in range(58,72)]  # Ce (58) .. Lu (71)
ACTINIDES   = [MASTER[z-1] for z in range(90,104)] # Th (90) .. Lr (103)

# SUBSHELL order (simple Aufbau, won't handle all transition exceptions)
SUBSHELLS = [
    (1,'s',2),
    (2,'s',2),(2,'p',6),
    (3,'s',2),(3,'p',6),(3,'d',10),
    (4,'s',2),(4,'p',6),(4,'d',10),(4,'f',14),
    (5,'s',2),(5,'p',6),(5,'d',10),(5,'f',14),
    (6,'s',2),(6,'p',6),(6,'d',10),
    (7,'s',2),(7,'p',6)
]

class Atom:
    def __init__(self, element):
        self.Z = element["Z"]
        self.symbol = element["symbol"]
        self.mass = element.get("mass", 0.0)
        self.electrons = element["Z"]  # neutral to start

    def electron_config(self):
        e = self.electrons
        cfg = {}
        for n, sub, max_e in SUBSHELLS:
            if e <= 0: cfg[f"{n}{sub}"]=0
            else:
                use = min(e,max_e); cfg[f"{n}{sub}"]=use; e-=use
        return cfg

    def ion_charge(self):
        return self.Z - self.electrons

    def ion_notation(self):
            c = self.ion_charge()
            if c==0: return self.symbol
            sign = "+" if c>0 else "−"
            mag = abs(c)
            return f"{self.symbol}{sign}" if mag==1 else f"{self.symbol}{mag}{sign}"

    def draw(self,surf,x,y,t):
            r_nucleus=int(24*scale)
            pygame.draw.circle(surf,(255,140,140),(x,y),r_nucleus)
            txt=font_sym.render(self.ion_notation(),True,(255,255,255))
            surf.blit(txt,(x-txt.get_width()//2,y-txt.get_height()//2))
            cfg=self.electron_config()
            radius_map={1:44,2:76,3:108,4:140,5:172,6:204,7:236}
            radius_map={n:int(r*scale) for n,r in radius_map.items()}
            shells={}
            for sub,cnt in cfg.items():
                n=int(sub[0])
                shells[n]=shells.get(n,0)+cnt
            for n,cnt in shells.items():
                if cnt<=0: continue
                r=radius_map.get(n,int(236*scale))
                for i in range(cnt):
                    angle=2*math.pi*i/cnt+t
                    ex=x+int(r*math.cos(angle))
                    ey=y+int(r*math.sin(angle))
                    pygame.draw.circle(surf,(120,200,255),(ex,ey),int(5*scale))
                pygame.draw.circle(surf,(200,200,200),(x,y),r,1)
    def draw_orbital_diagram(self, surf, x, y):
        cfg = self.electron_config()
        box_w, box_h = 20, 20
        padding = 4

        for idx, (subshell, cnt) in enumerate(cfg.items()):
            if cnt <= 0:
                continue
            n = int(subshell[0])
            sub_type = subshell[1]
            # number of orbitals
            orbitals = {'s':1, 'p':3, 'd':5, 'f':7}[sub_type]
            electrons_left = cnt
            for orb in range(orbitals):
                # compute position
                ox = x + orb * (box_w + padding)
                oy = y + idx * (box_h + padding)
                pygame.draw.rect(surf, (80,80,120), (ox, oy, box_w, box_h), 2)
                # fill electrons
                if electrons_left > 0:
                    # first electron (up arrow)
                    pygame.draw.polygon(surf, (120,200,255), [
                        (ox+box_w//2, oy+4), 
                        (ox+box_w//2-3, oy+12), 
                        (ox+box_w//2+3, oy+12)
                    ])
                    electrons_left -= 1
                if electrons_left > 0:
                    # second electron (down arrow)
                    pygame.draw.polygon(surf, (120,200,255), [
                        (ox+box_w//2, oy+box_h-4), 
                        (ox+box_w//2-3, oy+box_h-12), 
                        (ox+box_w//2+3, oy+box_h-12)
                    ])
                    electrons_left -= 1
    def ionize_to_noble_gas(self):
        # find the nearest noble gas both below and above
        lower = max([ng for ng in NOBLE_GASES if ng <= self.Z], default=0)
        upper = min([ng for ng in NOBLE_GASES if ng >= self.Z], default=self.Z)
        
        # choose the one that is closer to Z in terms of electrons to reach
        if (upper - self.Z) < (self.Z - lower):
            # gain electrons to reach upper noble gas (anion)
            self.electrons = upper
        else:
            # lose electrons to reach lower noble gas (cation)
            self.electrons = lower

    def electron_config_noble_gas(self):
        # find nearest noble gas with fewer electrons
        lower_ng = max([ng for ng in NOBLE_GASES if ng <= self.electrons], default=0)
        
        # compute full electron configuration
        full_cfg = self.electron_config()  # {subshell: count}
        
        # compute electron config for noble gas itself
        ng_cfg = Atom({"Z": lower_ng, "symbol": "", "mass":0}).electron_config() if lower_ng > 0 else {}
        
        # subtract noble gas electrons to get remaining config
        cfg_ng_shorthand = {}
        for subshell, cnt in full_cfg.items():
            ng_cnt = ng_cfg.get(subshell, 0)
            remaining = cnt - ng_cnt
            if remaining > 0:
                cfg_ng_shorthand[subshell] = remaining
        
        # format string
        noble_symbol = next((elem["symbol"] for elem in MASTER if elem["Z"]==lower_ng), None)
        prefix = f"[{noble_symbol}]" if noble_symbol else ""
        cfg_str = " ".join(f"{k}{v}" for k,v in cfg_ng_shorthand.items())
        
        return f"{prefix} {cfg_str}".strip()

# --- UI layout ---
rap = 64/46
s = 32
cell_w,cell_h=int(s*scale*rap),int(s*scale)

margin_x,margin_y=int(50*scale),int(50*scale)
ELEMENT_BUTTONS=[]
for z in range(1,119):
    if z in PG:
        period,group=PG[z]
        x=margin_x+(group-1)*cell_w
        y=margin_y+(period-1)*cell_h
        elem=MASTER[z-1].copy()
        elem["period"]=period; elem["group"]=group
        rect=pygame.Rect(x,y,cell_w-int(4*scale),cell_h-int(4*scale))
        ELEMENT_BUTTONS.append((rect,elem))

f_start_col=3
lan_y=margin_y+7*cell_h+int(18*scale)
for i,e in enumerate(LANTHANIDES):
    col=f_start_col-1+i
    x=margin_x+col*cell_w
    rect=pygame.Rect(x,lan_y,cell_w-int(4*scale),cell_h-int(4*scale))
    elem=e.copy(); elem["f_index"]=i+1; elem["f_series"]="lanthanide"
    ELEMENT_BUTTONS.append((rect,elem))

act_y=lan_y+cell_h+int(6*scale)
for i,e in enumerate(ACTINIDES):
    col=f_start_col-1+i
    x=margin_x+col*cell_w
    rect=pygame.Rect(x,act_y,cell_w-int(4*scale),cell_h-int(4*scale))
    elem=e.copy(); elem["f_index"]=i+1; elem["f_series"]="actinide"
    ELEMENT_BUTTONS.append((rect,elem))

inc_button=pygame.Rect(int(margin_x),HEIGHT-int(60*scale),int(90*scale),int(34*scale))
dec_button=pygame.Rect(int(margin_x+160*scale),HEIGHT-int(60*scale),int(90*scale),int(34*scale))
ionize_button=pygame.Rect(int(margin_x+320*scale),HEIGHT-int(60*scale),int(120*scale),int(34*scale))

# --- Initial selection ---
selected=Atom(MASTER[117])
time_counter=0
running=True


def draw_element_cell(surf,rect,elem):
    pygame.draw.rect(surf,(38,48,70),rect)
    pygame.draw.rect(surf,(60,75,110),rect,1)
    z_txt=font_small.render(str(elem["Z"]),True,(200,200,200))
    surf.blit(z_txt,(rect.x+4,rect.y+2))
    sym_txt=font_sym.render(elem["symbol"],True,(240,240,240))
    surf.blit(sym_txt,(rect.x+rect.w//2-sym_txt.get_width()//2,rect.y+rect.h//2-sym_txt.get_height()//2))

def draw_isotopes_panel(surf, atom, x, y):
    isotopes = get_isotopes(atom.symbol)
    header = font_stats.render("Isotopes (mass):", True, (200, 210, 240))
    surf.blit(header, (x, y))
    for i, m in enumerate(isotopes):
        txt = font_stats.render(f"{i+1}: {m}", True, (180, 200, 255))
        surf.blit(txt, (x, y + (i+1)*24))

# --- Main async loop ---
async def main():
    global running, time_counter, selected

    while running:
        dt = clock.tick(60) / 1000
        time_counter += dt * 0.7

        # --- Event handling ---
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                mx, my = ev.pos

                # element clicks
                for rect, elem in ELEMENT_BUTTONS:
                    if rect.collidepoint(mx, my):
                        selected = Atom(elem)
                        break

                # ionization buttons
                lower = max([ng for ng in NOBLE_GASES if ng <= selected.Z], default=0)
                upper = min([ng for ng in NOBLE_GASES if ng >= selected.Z], default=selected.Z)

                if inc_button.collidepoint(mx, my) and selected.electrons < upper:
                    selected.electrons += 1
                if dec_button.collidepoint(mx, my) and selected.electrons > lower:
                    selected.electrons -= 1
                if ionize_button.collidepoint(mx, my):
                    # simple ionize to nearest noble gas
                    if (upper - selected.Z) < (selected.Z - lower):
                        selected.electrons = upper
                    else:
                        selected.electrons = lower

        # --- Drawing ---
        screen.fill((12, 18, 30))

        # Header
        screen.blit(font_right.render("Tabelul periodic al elementelor", True, (220, 220, 240)),
                    (margin_x, margin_y - int(20 * scale)))

        # Draw all element cells
        for rect, elem in ELEMENT_BUTTONS:
            draw_element_cell(screen, rect, elem)

        # Lanthanide / Actinide labels
        lan_label = font_right.render("Lantanide", True, (200, 200, 220))
        act_label = font_right.render("Actinide", True, (200, 200, 220))
        screen.blit(lan_label, (margin_x + (f_start_col - 1) * cell_w - int(80 * scale), lan_y - int(20 * scale)))
        screen.blit(act_label, (margin_x + (f_start_col - 1) * cell_w - int(80 * scale), act_y - int(20 * scale)))

        # Draw ionization buttons
        pygame.draw.rect(screen, (70, 80, 120), inc_button)
        pygame.draw.rect(screen, (70, 80, 120), dec_button)
        pygame.draw.rect(screen, (70, 80, 120), ionize_button)
        screen.blit(font_small.render("+ Electron", True, (230, 230, 240)), (inc_button.x + int(15 * scale), inc_button.y + int(8 * scale)))
        screen.blit(font_small.render("- Electron", True, (230, 230, 240)), (dec_button.x + int(15 * scale), dec_button.y + int(8 * scale)))
        screen.blit(font_small.render("Ionizare gaz nobil", True, (230, 230, 240)), (ionize_button.x + int(8 * scale), ionize_button.y + int(8 * scale)))

        screen.blit(font_right.render("Creat de Furdui Bogdan-Andrei, C.N.P Regina Maria Deva, Clasa 9M", True, (230, 230, 240)),  (int(WIDTH * 0.65),int(HEIGHT * 0.1)))
        screen.blit(font_right.render("Realizat in Python+PyGame, rulat Web cu PygBag", True, (230, 230, 240)), (int(WIDTH * 0.7),int(HEIGHT * 0.15)))
        screen.blit(font_right.render("github.com/ElectronicEXE/Ionizare_atomi", True, (230, 230, 240)), (int(WIDTH * 0.71),int(HEIGHT * 0.15)))

        # Draw selected atom
        cx = int(WIDTH * 0.78)
        cy = int(HEIGHT * 0.63)
        selected.draw(screen, cx, cy, time_counter)

        # Draw stats panel
        cfg = selected.electron_config()
        cfg_str = "  ".join(f"{k}{v}" for k, v in cfg.items() if v > 0)
        sx = int(WIDTH * 0.05)
        sy = int(HEIGHT * 0.1)
        st_lines = [
            f"Nume / Simbol: {selected.symbol}",
            f"Ion: {selected.ion_notation()}",
            f"Z (protoni): {selected.Z}",
            f"Electroni: {selected.electrons}",
            f"Masa (aprox): {selected.mass}",
            "Configuratia electronica:",cfg_str,
            f"Configuratie prescurtata: {selected.electron_config_noble_gas()}"
        ]
        table_left = margin_x
        table_top = margin_y
        table_right = margin_x + 18 * cell_w
        table_bottom = margin_y + 12 * cell_h
        sx = table_left + 20
        sy = table_bottom
        for i, line in enumerate(st_lines):
            screen.blit(font_stats.render(line, True, (210, 210, 230)), (sx, (sy + i * int(21 * scale))))

        # --- Optional: draw isotopes panel if desired ---
        # (this scales similarly)

        # iso_x = sx
        # iso_y = sy + len(st_lines) * (font_stats.get_height() + 2) + 10
        # isotopes = ISOTOPES.get(selected.symbol, [selected.mass])
        # header = font_stats.render("Isotopes (mass):", True, (200, 210, 240))
        # screen.blit(header, (iso_x, iso_y))
        # for i, m in enumerate(isotopes):
        #     txt = font_stats.render(f"{i+1}: {m}", True, (180, 200, 255))
        #     screen.blit(txt, (iso_x, iso_y + (i + 1) * (font_stats.get_height() + 4)))


        pygame.display.flip()
        await asyncio.sleep(0)


# Entry point for Pygbag
asyncio.run(main())
pygame.quit()

