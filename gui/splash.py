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
