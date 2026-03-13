# Stopwatch / Timer App - Standalone Version
import time
import threading
import sys

def stopwatch_timer_app():
    print("=== Stopwatch & Timer ===")
    
    while True:
        print("\n1. Stopwatch")
        print("2. Countdown Timer")
        print("3. Exit")
        
        choice = input("\nChoose option (1-3): ").strip()
        
        if choice == '1':
            stopwatch()
        elif choice == '2':
            countdown_timer()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option")

def stopwatch():
    print("\n" + "="*30)
    print("         STOPWATCH")
    print("="*30)
    print("Commands:")
    print("  's' = Start/Stop")
    print("  'r' = Reset")
    print("  'l' = Lap time")
    print("  'q' = Quit")
    print("-"*30)
    
    start_time = None
    total_elapsed = 0
    running = False
    lap_counter = 1
    
    def display_time():
        if running and start_time:
            current_time = total_elapsed + (time.time() - start_time)
        else:
            current_time = total_elapsed
        return format_time(current_time)
    
    while True:
        status = "RUNNING" if running else ("STOPPED" if total_elapsed > 0 else "READY")
        print(f"\rTime: {display_time()} [{status}]", end="")
        
        try:
            command = input("\nCommand: ").strip().lower()
            
            if command == 's':
                if running:
                    # Stop
                    total_elapsed += time.time() - start_time
                    running = False
                    print(f"⏸️  Stopped at: {display_time()}")
                else:
                    # Start
                    start_time = time.time()
                    running = True
                    print("▶️  Started!")
            
            elif command == 'r':
                total_elapsed = 0
                running = False
                lap_counter = 1
                print("🔄 Reset!")
            
            elif command == 'l':
                if running or total_elapsed > 0:
                    current_time = total_elapsed + (time.time() - start_time) if running else total_elapsed
                    print(f"🏁 Lap {lap_counter}: {format_time(current_time)}")
                    lap_counter += 1
                else:
                    print("⚠️  Start the stopwatch first!")
            
            elif command == 'q':
                final_time = total_elapsed + (time.time() - start_time) if running else total_elapsed
                if final_time > 0:
                    print(f"\n⏱️  Final time: {format_time(final_time)}")
                print("👋 Stopwatch closed!")
                break
            
            else:
                print("❌ Invalid command! Use: s/r/l/q")
        
        except KeyboardInterrupt:
            print("\n\n👋 Stopwatch interrupted!")
            break

def countdown_timer():
    print("\n" + "="*30)
    print("      COUNTDOWN TIMER")
    print("="*30)
    
    # Get time input
    while True:
        try:
            print("Enter countdown time:")
            hours = int(input("Hours (0-23): ") or "0")
            minutes = int(input("Minutes (0-59): ") or "0")
            seconds = int(input("Seconds (0-59): ") or "0")
            
            if hours < 0 or minutes < 0 or seconds < 0:
                print("❌ Time values cannot be negative!")
                continue
            
            if hours > 23 or minutes > 59 or seconds > 59:
                print("❌ Invalid time values!")
                continue
            
            total_seconds = hours * 3600 + minutes * 60 + seconds
            
            if total_seconds == 0:
                print("❌ Timer must be greater than 0!")
                continue
            
            break
            
        except ValueError:
            print("❌ Please enter valid numbers!")
    
    print(f"\n⏰ Timer set for: {format_time(total_seconds)}")
    print("Press Ctrl+C to cancel timer")
    print("-" * 30)
    
    try:
        original_time = total_seconds
        
        while total_seconds > 0:
            # Calculate progress bar
            progress = (original_time - total_seconds) / original_time
            bar_length = 20
            filled = int(bar_length * progress)
            bar = "█" * filled + "░" * (bar_length - filled)
            
            # Display countdown
            print(f"\r⏱️  {format_time(total_seconds)} [{bar}] {progress*100:.0f}%", end="", flush=True)
            
            time.sleep(1)
            total_seconds -= 1
        
        # Timer finished
        print(f"\n\n🔔 TIME'S UP! 🔔")
        print("⏰ Timer completed!")
        
        # Alarm sequence
        print("\n🚨 ALARM 🚨")
        for i in range(5):
            print(f"BEEP #{i+1}!", end=" ", flush=True)
            time.sleep(0.8)
        
        print("\n\n✅ Timer finished successfully!")
        input("Press Enter to continue...")
        
    except KeyboardInterrupt:
        remaining = format_time(total_seconds)
        print(f"\n\n⏹️  Timer cancelled!")
        print(f"📊 Time remaining: {remaining}")
        print(f"📈 Time elapsed: {format_time(original_time - total_seconds)}")

def format_time(seconds):
    """Convert seconds to HH:MM:SS format"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"

def show_banner():
    """Display a nice banner when starting the app"""
    print("\n" + "="*50)
    print("🕐           STOPWATCH & TIMER APP            🕐")
    print("="*50)
    print("📱 A simple but powerful timing tool")
    print("⏱️  Accurate to the second")
    print("🎯 Perfect for workouts, cooking, studying!")
    print("="*50)

if __name__ == "__main__":
    show_banner()
    try:
        stopwatch_timer_app()
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for using Stopwatch & Timer!")
        print("💫 Have a great day!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("🔧 Please restart the application")