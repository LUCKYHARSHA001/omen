# gui/splash.py
import os
import math
import random
import pygame
from PIL import Image

# Cyber Cyan & Deep Void Theme 🌌⚡
COLOR_BG_TOP = (1, 4, 10)
COLOR_BG_BOT = (0, 1, 3)
COLOR_WHITE = (255, 255, 255)
COLOR_CYAN_GLOW = (0, 240, 255)
COLOR_CYAN_BRIGHT = (200, 252, 255)
COLOR_TEAL_DARK = (0, 40, 55)
COLOR_MUTED = (80, 140, 160)

class DualColumnHackerScript:
    """Dense multi-column background code stream matching video style 📜🥷"""
    def __init__(self, font, width, height):
        self.font = font
        self.w = width
        self.h = height
        self.y_offset_left = 0.0
        self.y_offset_right = 0.0
        self.speed_left = 1.8
        self.speed_right = 2.4

        self.code_snippets = [
            "void* alloc_mem(size_t sz) {",
            "    return mmap(NULL, sz, PROT_READ|PROT_WRITE);",
            "}",
            "int inject_shellcode(pid_t target) {",
            "    ptrace(PTRACE_ATTACH, target, NULL, NULL);",
            "    struct user_regs_struct regs;",
            "    ptrace(PTRACE_GETREGS, target, NULL, &regs);",
            "    regs.rip = 0x7fff9b200000;",
            "    ptrace(PTRACE_SETREGS, target, NULL, &regs);",
            "    return 0;",
            "}",
            "#define SYS_EXECVE 59",
            "mov eax, 0x3b",
            "syscall ; invoke execve",
            "if (check_airgap_status() == 0) {",
            "    isolate_network_interface('eth0');",
            "}",
            "char key[32] = {0x00, 0x13, 0x37, 0xFF};",
            "aes_decrypt_block(buffer, key, 256);",
            "for (int i=0; i<64; i++) {",
            "    pwn_buffer[i] = 0x90; // NOP sled",
            "}",
            "connect(sock, (struct sockaddr*)&sin, sizeof(sin));",
            "system('iptables -F && iptables -X');",
            "0x00401000: 48 89 e5 48 83 ec 10",
            "0x00401008: c7 45 fc 00 00 00 00",
            "0x0040100f: e8 00 00 00 00 e8 12",
            "[+] OVERRIDING KERNEL SECURITY POLICY",
            "[SYS] RSA-4096 HANDSHAKE COMPLETED",
            "db_query('SELECT * FROM tokens WHERE active=1');",
        ]

        self.left_lines = [random.choice(self.code_snippets) for _ in range(35)]
        self.right_lines = [random.choice(self.code_snippets) for _ in range(35)]

    def update(self):
        # Left column scroll
        self.y_offset_left += self.speed_left
        if self.y_offset_left >= 16:
            self.y_offset_left = 0
            self.left_lines.pop(0)
            self.left_lines.append(random.choice(self.code_snippets))

        # Right column scroll
        self.y_offset_right += self.speed_right
        if self.y_offset_right >= 16:
            self.y_offset_right = 0
            self.right_lines.pop(0)
            self.right_lines.append(random.choice(self.code_snippets))

    def draw(self, surface):
        # Left Script Wall
        for i, line in enumerate(self.left_lines):
            y_pos = i * 16 - self.y_offset_left
            if -20 <= y_pos <= self.h:
                txt = self.font.render(line, True, COLOR_CYAN_GLOW)
                txt.set_alpha(50)
                surface.blit(txt, (20, y_pos))

        # Right Script Wall
        for i, line in enumerate(self.right_lines):
            y_pos = i * 16 - self.y_offset_right
            if -20 <= y_pos <= self.h:
                txt = self.font.render(line, True, COLOR_CYAN_GLOW)
                txt.set_alpha(50)
                surface.blit(txt, (self.w - txt.get_width() - 20, y_pos))

class SubpixelEmberParticle:
    """Sub-pixel floating embers rising smoothly like video 💫🔥"""
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.reset(bottom=False)

    def reset(self, bottom=True):
        self.x = float(random.randint(0, self.w))
        self.y = float(random.randint(self.h - 20, self.h) if bottom else random.randint(0, self.h))
        self.vx = random.uniform(-0.5, 0.5)
        self.vy = random.uniform(-1.0, -2.8)
        self.size = random.uniform(1.2, 3.2)
        self.alpha = float(random.randint(100, 255))
        self.fade_speed = random.uniform(0.8, 2.2)
        self.phase = random.uniform(0, math.pi * 2)

    def update(self):
        self.phase += 0.04
        self.x += self.vx + math.sin(self.phase) * 0.5
        self.y += self.vy
        self.alpha -= self.fade_speed
        if self.alpha <= 0 or self.y < 0:
            self.reset(bottom=True)

    def draw(self, surface):
        s = pygame.Surface((int(self.size * 2 + 2), int(self.size * 2 + 2)), pygame.SRCALPHA)
        ratio = max(0.0, min(1.0, self.y / self.h))
        r = int(0 * (1 - ratio) + 180 * ratio)
        g = int(240 * (1 - ratio) + 250 * ratio)
        b = 255
        color = (r, g, b, int(self.alpha))
        pygame.draw.circle(s, color, (int(self.size + 1), int(self.size + 1)), self.size)
        surface.blit(s, (int(self.x), int(self.y)), special_flags=pygame.BLEND_ADD)

class OmenSplashScreen:
    def __init__(self, root, on_complete):
        self.root = root
        self.on_complete = on_complete
        
        self.root.withdraw()
        
        pygame.init()
        pygame.font.init()
        
        self.width, self.height = 800, 540
        self.screen = pygame.display.set_mode((self.width, self.height), pygame.NOFRAME)
        pygame.display.set_caption("OMEN // PROTOCOL INITIALIZATION")
        
        self.clock = pygame.time.Clock()
        self.font_main = pygame.font.SysFont("Consolas", 13, bold=True)
        self.font_small = pygame.font.SysFont("Consolas", 10, bold=True)
        self.font_code = pygame.font.SysFont("Consolas", 11)
        self.font_large = pygame.font.SysFont("Consolas", 26, bold=True)

        self.hacker_script = DualColumnHackerScript(self.font_code, self.width, self.height)
        self.particles = [SubpixelEmberParticle(self.width, self.height) for _ in range(140)]
        
        # Smooth Vertical Gradient 🌌
        self.bg_gradient = pygame.Surface((self.width, self.height))
        for y in range(self.height):
            interp = y / self.height
            r = int(COLOR_BG_TOP[0] * (1 - interp) + COLOR_BG_BOT[0] * interp)
            g = int(COLOR_BG_TOP[1] * (1 - interp) + COLOR_BG_BOT[1] * interp)
            b = int(COLOR_BG_TOP[2] * (1 - interp) + COLOR_BG_BOT[2] * interp)
            pygame.draw.line(self.bg_gradient, (r, g, b), (0, y), (self.width, y))

        self.logo_surf = self.load_white_logo()
        self.progress = 0.0
        self.scan_y = 0.0
        self.run()

    def load_white_logo(self):
        """Loads logo with perfect aspect ratio and pure white pixels ⚪"""
        possible_paths = [
            os.path.join("gui", "logo.png.jpeg"),
            os.path.join("gui", "logo.png"),
            os.path.join("gui", "logo.jpeg"),
            os.path.join("gui", "logo.jpg"),
        ]
        
        logo_path = None
        for path in possible_paths:
            if os.path.exists(path):
                logo_path = path
                break

        if not logo_path:
            surf = pygame.Surface((230, 230), pygame.SRCALPHA)
            pygame.draw.circle(surf, COLOR_WHITE, (115, 115), 95, 4)
            return surf

        try:
            img = Image.open(logo_path).convert("RGBA")
            datas = img.getdata()
            new_data = []
            
            for item in datas:
                if item[0] < 40 and item[1] < 40 and item[2] < 40:
                    new_data.append((0, 0, 0, 0))
                else:
                    alpha = item[3] if len(item) > 3 else 255
                    new_data.append((255, 255, 255, alpha))
                    
            img.putdata(new_data)
            
            w, h = img.size
            max_size = 230
            if w > h:
                new_w = max_size
                new_h = int(h * (max_size / float(w)))
            else:
                new_h = max_size
                new_w = int(w * (max_size / float(h)))
                
            img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
            return pygame.image.fromstring(img.tobytes(), img.size, img.mode)
        except Exception:
            surf = pygame.Surface((230, 230), pygame.SRCALPHA)
            pygame.draw.circle(surf, COLOR_WHITE, (115, 115), 95, 4)
            return surf

    def draw_top_hud(self):
        """Top Cyber Framework Header 🖥️⚡"""
        p, clen = 15, 25
        pygame.draw.lines(self.screen, COLOR_CYAN_GLOW, False, [(p, p + clen), (p, p), (p + clen, p)], 2)
        pygame.draw.lines(self.screen, COLOR_CYAN_GLOW, False, [(self.width - p - clen, p), (self.width - p, p), (self.width - p, p + clen)], 2)

        title_txt = self.font_main.render("OMEN // FORENSIC ISOLATION OS", True, COLOR_CYAN_BRIGHT)
        self.screen.blit(title_txt, (p + 35, p + 2))

        stats_txt = self.font_small.render("AIR-GAP: ACTIVE  |  SECURE CORE  |  NET: OFFLINE", True, COLOR_MUTED)
        self.screen.blit(stats_txt, (self.width - stats_txt.get_width() - p - 35, p + 4))

        pygame.draw.line(self.screen, COLOR_TEAL_DARK, (p + 30, p + 24), (self.width - p - 30, p + 24), 1)

    def run(self):
        running = True
        cx, cy = self.width // 2, self.height // 2 - 15

        while running:
            self.clock.tick(60) # Capped 60 FPS ⚡
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            if self.progress < 100:
                self.progress += 0.45
            else:
                pygame.time.delay(300)
                running = False

            # 1. Void Gradient Background 🌌
            self.screen.blit(self.bg_gradient, (0, 0))

            # 2. Dense Scrolling Script Walls (Left & Right) 📜💻
            self.hacker_script.update()
            self.hacker_script.draw(self.screen)

            # 3. Dark Vignette Depth Mask 🕶️
            dark_overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            dark_overlay.fill((1, 3, 6, 175))
            self.screen.blit(dark_overlay, (0, 0))

            # 4. Rising Embers & Particles 🔥
            for p in self.particles:
                p.update()
                p.draw(self.screen)

            # 5. Top HUD Telemetry 🖥️
            self.draw_top_hud()

            # 6. Render Pure White Logo ONLY (No Reflection) 🤍
            logo_rect = self.logo_surf.get_rect(center=(cx, cy))
            self.screen.blit(self.logo_surf, logo_rect)

            # 7. Laser Scanline Beam ⚡
            self.scan_y = (self.scan_y + 2.5) % self.height
            scan_surf = pygame.Surface((self.width, 2), pygame.SRCALPHA)
            scan_surf.fill((*COLOR_CYAN_GLOW, 150))
            self.screen.blit(scan_surf, (0, int(self.scan_y)))

            # 8. Terminal HUD Telemetry & Progress Meter 📟
            prog_txt = self.font_large.render(f"{int(self.progress)}%", True, COLOR_WHITE)
            self.screen.blit(prog_txt, prog_txt.get_rect(center=(cx, cy + 145)))

            status_str = "EXECUTING EXPLOIT PAYLOADS..." if self.progress < 50 else "OMEN WORKSTATION ONLINE"
            status_txt = self.font_main.render(f"[►] {status_str}", True, COLOR_CYAN_GLOW)
            self.screen.blit(status_txt, status_txt.get_rect(center=(cx, cy + 180)))

            # Neon Gradient Progress Bar 🌈⚡
            pygame.draw.rect(self.screen, COLOR_TEAL_DARK, (cx - 150, cy + 205, 300, 4), border_radius=2)
            bar_w = int(3 * self.progress)
            if bar_w > 0:
                bar_surf = pygame.Surface((bar_w, 4))
                for bx in range(bar_w):
                    t = bx / 300.0
                    r = int(0 * (1 - t) + 180 * t)
                    g = int(240 * (1 - t) + 255 * t)
                    b = 255
                    pygame.draw.line(bar_surf, (r, g, b), (bx, 0), (bx, 3))
                self.screen.blit(bar_surf, (cx - 150, cy + 205))

            pygame.display.flip()

        pygame.quit()
        self.root.deiconify()
        self.on_complete()