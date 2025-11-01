from config import Config
from ui import UI

if __name__ == "__main__":
    config: Config = Config()
    app = UI(config=config)
    app.mainloop()