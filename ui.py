from customtkinter import *
from tkinter import messagebox
from typing import Optional
import webbrowser
from PIL import Image, ImageTk
import platform
import os
import sys

from config import Config
from listener import Listener

def resource_path(relative_path):
    """Get absolute path to resource for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class UI(CTk):
    def __init__(
        self,
        config: Config = Config(),
    ) -> None:
        super().__init__()
        self.title(config.APP_NAME)
        self.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        self.resizable(False, False)

        self.secret_counter: int = 0
        self.isListening: bool = False
        self.current_listener: Optional[Listener] = None
        self.config: Config = config
        
        self.set_window_icon()
        self.__populateUI()


    def set_window_icon(self):
        try:
            icon_path = resource_path("assets/icon.ico")
            if os.path.exists(icon_path):
                self.iconbitmap(icon_path)
            else:
                print("Icon not found, but continuing...")
        except Exception as e:
            print(f"Icon error (non-critical): {e}")

    def __populateUI(self) -> None:
        main_frame = CTkFrame(self)
        main_frame.pack(fill="both", expand=True)
        
        header_frame = CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(pady=(10, 5))
        
        self.title = CTkLabel(
            header_frame, 
            text="CoinPinger", 
            font=("Arial", 28, "bold"),
            text_color="#2CC985"
        )
        self.title.pack(pady=0)
        self.title.bind("<Button-1>", self.__secret_menu)

        subtitle = CTkLabel(
            header_frame,
            text="Powered by CoinGecko API",
            font=("Arial", 10, "italic"),
            text_color="gray70",
            cursor="hand2",
            width=200,
        )
        subtitle.pack(padx=1)
        subtitle.bind("<Button-1>", lambda e: webbrowser.open_new("https://www.coingecko.com"))
        
        form_frame = CTkFrame(main_frame, fg_color="transparent")
        form_frame.pack(pady=(0, 5), fill="x")
        
        coin_frame = CTkFrame(form_frame, fg_color="transparent")
        coin_frame.pack(pady=8, padx=10, fill="x")
        
        coin_label = CTkLabel(
            coin_frame,
            text="Coin Symbol",
            font=("Arial", 16, "bold"),
            anchor="w"
        )
        coin_label.pack(fill="x", padx=10)
        
        self.coin_entry = CTkEntry(
            coin_frame,
            placeholder_text="Enter Coin Symbol (e.g., BTC, ETH, SOL)",
            width=300,
            height=40,
            font=("Arial", 14)
        )
        self.coin_entry.pack(pady=(8, 0), fill="x", padx=10)
        
        price_frame = CTkFrame(form_frame, fg_color="transparent")
        price_frame.pack(pady=12, padx=10, fill="x")
        
        price_label = CTkLabel(
            price_frame,
            text="Target Price ($)",
            font=("Arial", 16, "bold"),
            anchor="w"
        )
        price_label.pack(fill="x", padx=10)
        
        self.price_entry = CTkEntry(
            price_frame,
            placeholder_text="Enter Target Price (e.g., 30000.50)",
            width=300,
            height=40,
            font=("Arial", 14)
        )
        self.price_entry.pack(pady=(8, 0), fill="x", padx=10)
        
        button_frame = CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=(5, 0), fill="both", expand=True)
        
        self.notify_button = CTkButton(
            button_frame,
            text="Set Price Alert",
            command=lambda: self.__set_notification(
                self.coin_entry.get().strip().upper(), 
                self.price_entry.get().strip()
            ),
            width=200,
            height=45,
            font=("Arial", 16, "bold"),
            fg_color="#2CC985",
            hover_color="#25A971",
            corner_radius=10
        )
        self.notify_button.pack(pady=0)
        
        self.status_label = CTkLabel(
            button_frame,
            text="",
            font=("Arial", 14, "bold"),
            text_color="gray70"
        )
        self.status_label.pack(pady=(7, 5))
        
        self.coin_entry.focus()
        self.coin_entry.bind("<Return>", self.__on_enter_key)
        self.price_entry.bind("<Return>", self.__on_enter_key)
    
    def __on_enter_key(self, event):
        self.__set_notification(
            self.coin_entry.get().strip().upper(), 
            self.price_entry.get().strip()
        )
    
    def __secret_menu(self, event) -> None:
        self.secret_counter += 1
        if self.secret_counter >= 5:
            self.secret_counter = 0
            
            secret_frame = CTkFrame(self)
            secret_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
            secret_frame.tkraise()

            api_label = CTkLabel(
                secret_frame,
                text="Secret API Key",
                font=("Arial", 16, "bold"),
                anchor="center"
            )
            api_label.pack(fill="x", padx=10, pady=(15, 0))

            self.api_entry = CTkEntry(
                secret_frame,
                placeholder_text="Enter your secret API key",
                width=300,
                height=40,
                font=("Arial", 14),
            )
            self.api_entry.pack(pady=(40, 10), padx=20)
            self.api_entry.focus()
            self.api_entry.insert(0, self.config.API_KEY if self.config.API_KEY else "")
            self.api_entry.bind("<Return>", lambda event: self.__save_api_key(secret_frame))

            api_button = CTkButton(
                secret_frame,
                text="Save API Key",
                command=lambda: self.__save_api_key(secret_frame),
                width=200,
                height=45,
                font=("Arial", 16, "bold"),
                fg_color="#2CC985",
                hover_color="#25A971",
                corner_radius=10
            )
            api_button.pack(pady=(40, 10))

    def __save_api_key(self, frame: CTkFrame) -> None:
        api_key = self.api_entry.get().strip()
        if api_key:
            self.config.API_KEY = api_key
            frame.destroy()
            self.status_label.configure(text="API Key saved successfully!", text_color="green")
        else:
            error_response: str = messagebox.showerror("Error", "API Key cannot be empty")
            if error_response == "ok":
                frame.destroy()
                self.status_label.configure(text="API Key save cancelled", text_color="red")

    def __set_notification(self, coin: str, target_price: str) -> None:
        try:
            coin_name: str = self.config.COINS[coin]
        except KeyError:
            messagebox.showerror("Error", f"Coin symbol '{coin}' is not supported")
            self.status_label.configure(text="Invalid coin symbol entered", text_color="red")
            return
        
        if self.isListening:
            self.__stop_listener()
            self.status_label.configure(text="Stopped current alert", text_color="gray70")
            self.notify_button.configure(text="Set Price Alert", fg_color="#2CC985", hover_color="#25A971")
            self.isListening = False
        else:
            if not coin or not target_price:
                self.status_label.configure(text="Please enter both coin symbol and target price", text_color="red")
                return
            try:
                target_price_float: float = float(target_price)
            except ValueError:
                self.status_label.configure(text="Please enter a valid price number", text_color="red")
                return

            if self.__start_listener(coin_name, target_price_float):
                self.status_label.configure(text=f"Alert set for {coin.upper()} at ${target_price}", text_color="green")
                self.notify_button.configure(text="Stop Alert", fg_color="#FF5733", hover_color="#E04E2A")
                self.isListening = True
            else:
                self.status_label.configure(text="Failed to set alert", text_color="red")

    def __start_listener(self, coin: str, target_price: float) -> bool:
        """Start a new price listener"""
        try:
            # Stop any existing listener first
            if self.current_listener and self.current_listener.is_running:
                self.current_listener.stop()
            
            # Create and start new listener
            self.current_listener = Listener(
                config=self.config,
                coin=coin,
                price=target_price,
                callback=self.__on_price_alert
            )
            self.current_listener.start()
            return True
            
        except Exception as e:
            print(f"Error starting listener: {e}")
            return False
        
    def __stop_listener(self) -> None:
        """Stop the current listener"""
        if self.current_listener and self.current_listener.is_running:
            self.current_listener.stop()
            self.current_listener = None

    def __on_price_alert(self, coin: str, current_price: float, target_price: float) -> None:
        """Callback when price target is reached"""
        # This runs in the listener thread, so we need to use thread-safe GUI updates
        self.after(0, self.__show_notification, coin, current_price, target_price)

    def __show_notification(
        self,
        coin: str,
        current_price: float,
        target_price: float,
    ) -> None:
        message = f"{coin} hit ${current_price:.2f}"
        try:
            if platform.system() == "Windows":
                from winotify import Notification, audio
        
                toast = Notification(
                    app_id="CoinPinger",
                    title=f"🚨 {coin.title()} Price Alert!",
                    msg=f"Target price reached!\nCurrent: {current_price:.2f}\nTarget: {target_price:.2f}",
                    duration="long",
                    icon=resource_path("assets/icon.ico")
                )
                
                # Add sound
                toast.set_audio(audio.Default, loop=False)
                
                # Show notification
                toast.show()
            else:
                # For other platforms, use Tkinter messagebox
                messagebox.showinfo("Price Alert!", message)  
        except Exception as e:
            print(f"Native notification failed: {e}")
            # Fallback to Tkinter
            messagebox.showinfo("Price Alert!", message)
        finally:
            # Always update GUI
            self.__handle_alert_gui(coin, current_price, target_price)
    
    def __handle_alert_gui(self, coin: str, current_price: float, target_price: float) -> None:
        """Update GUI when alert is triggered"""
        message = f"{coin} hit ${current_price:.2f}"
        # Update UI
        self.status_label.configure(text=message, text_color="orange")
        self.notify_button.configure(text="Set Price Alert", fg_color="#2CC985", hover_color="#25A971")
        self.isListening = False
        self.current_listener = None

    def destroy(self) -> None:
        """Clean up when window is closed"""
        self.__stop_listener()
        super().destroy()