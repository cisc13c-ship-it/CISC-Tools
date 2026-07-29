#!/usr/bin/env python3
"""
CISC Monetizador - Versión Consolidada y Limpia
App Android (Kivy) con panel de acceso protegido.
"""

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.clock import Clock
import time

# Configuración
CLAVE_MAESTRA = "0kkalpastel"          # Cambia esta clave si lo deseas
TITULO_APP = "CISC Monetizador"
BALANCE_INICIAL = 612.15


class MonetizadorCISC(App):
    def build(self):
        self.title = TITULO_APP
        Window.clearcolor = (0.05, 0.05, 0.08, 1)

        self.layout = BoxLayout(orientation="vertical", padding=24, spacing=16)

        # Título
        self.title_label = Label(
            text="[ CISC SYSTEM ]",
            font_size="22sp",
            bold=True,
            color=(0, 1, 0.7, 1),
            size_hint=(1, 0.15)
        )
        self.layout.add_widget(self.title_label)

        # Estado
        self.status_label = Label(
            text="Sistema bloqueado\nIngresa la clave maestra",
            halign="center",
            valign="middle",
            font_size="18sp",
            color=(0.9, 0.9, 0.9, 1),
            size_hint=(1, 0.35)
        )
        self.status_label.bind(size=self.status_label.setter("text_size"))
        self.layout.add_widget(self.status_label)

        # Campo de contraseña
        self.pass_input = TextInput(
            hint_text="Clave maestra",
            password=True,
            multiline=False,
            size_hint=(1, 0.15),
            font_size="18sp",
            background_color=(0.12, 0.12, 0.16, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(0, 1, 0.7, 1)
        )
        self.layout.add_widget(self.pass_input)

        # Botón de acceso
        self.btn_access = Button(
            text="ACCEDER",
            size_hint=(1, 0.18),
            background_color=(0, 0.75, 0.55, 1),
            color=(0, 0, 0, 1),
            font_size="18sp",
            bold=True
        )
        self.btn_access.bind(on_press=self.verificar_clave)
        self.layout.add_widget(self.btn_access)

        # Botón secundario (solo visible después de login)
        self.btn_accion = Button(
            text="Iniciar Cosecha",
            size_hint=(1, 0.15),
            background_color=(0.15, 0.15, 0.22, 1),
            color=(0.7, 0.7, 0.7, 1),
            font_size="16sp",
            disabled=True,
            opacity=0.4
        )
        self.btn_accion.bind(on_press=self.iniciar_cosecha)
        self.layout.add_widget(self.btn_accion)

        self.logueado = False
        self.balance = BALANCE_INICIAL
        self.cosechando = False

        return self.layout

    def verificar_clave(self, instance):
        if self.pass_input.text.strip() == CLAVE_MAESTRA:
            self.logueado = True
            self.status_label.text = f"Acceso concedido\nBalance: ${self.balance:.2f}\nEstado: Listo"
            self.status_label.color = (0, 1, 0.6, 1)
            self.btn_access.text = "SESIÓN ACTIVA"
            self.btn_access.background_color = (0.1, 0.4, 0.3, 1)
            self.btn_accion.disabled = False
            self.btn_accion.opacity = 1
            self.btn_accion.color = (0, 1, 0.7, 1)
            self.pass_input.disabled = True
        else:
            self.status_label.text = "Clave incorrecta\nIntento registrado"
            self.status_label.color = (1, 0.3, 0.3, 1)
            self.pass_input.text = ""

    def iniciar_cosecha(self, instance):
        if not self.logueado:
            return

        if not self.cosechando:
            self.cosechando = True
            self.btn_accion.text = "Detener Cosecha"
            self.status_label.text = f"Cosechando...\nBalance: ${self.balance:.2f}"
            self.status_label.color = (0, 0.9, 1, 1)
            Clock.schedule_interval(self.actualizar_balance, 2.5)
        else:
            self.cosechando = False
            self.btn_accion.text = "Iniciar Cosecha"
            self.status_label.text = f"Cosecha detenida\nBalance: ${self.balance:.2f}"
            self.status_label.color = (0.9, 0.8, 0.2, 1)
            Clock.unschedule(self.actualizar_balance)

    def actualizar_balance(self, dt):
        # Simulación simple de incremento (puedes cambiar la lógica real después)
        incremento = 0.37
        self.balance += incremento
        self.status_label.text = f"Cosechando...\nBalance: ${self.balance:.2f}"
        return self.cosechando


if __name__ == "__main__":
    MonetizadorCISC().run()
