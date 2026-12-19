# Day 95 - Space Invaders 

## Course Requirements 🦖

Using Python Turtle, build the classic shoot 'em up game - space invaders game.

See the Space Invaders Wikipedia Page at https://en.wikipedia.org/wiki/Space_Invaders

Your space ship can move left and right and it can hit some alien ships. 

Every second the aliens will move closer to your ship. 

Once the aliens touch your ship then it's game over. 

There are usually some barriers between you and the aliens which offers you defensive positions.

You can play the game here https://elgoog.im/space-invaders/

## Development Notes 😄

### 12/19/26, Getting Organized 📋

Okay, for my Professional Portfolio the status is...

Day 82 - Text to Morse Code Converter ✅
Day 83 - Portfolio Website (my pride and joy) ✅❤️
Day 84 - Tick Tac Toe ✅
Day 85 - Image Watermarking Desktop app ✅
Day 86 - Typing Speed Test (what a nightmare) ✅
Day 87 - Breakout Game (okay, a little fun) ✅
Day 88 - Cafe and Wifi Website (hmmm, feels like already done but need to check...regardless make this work for home)
Day 89 - Todo List
Day 90 - Disappearing Text Writing App (Write for Your Life) ✅👾👍🏾
Day 91 - Convert PDF to Audiobook (and then research opposite direction of MP3 to text transcriber)
Day 92 - Image Colour Palette Generator👾✅
Day 93 - Custom Web Scrapper
Day 94 - Automate the Google Dinosaur Game👾😕✅
Day 95 - Space Invaders 👾⬅️
Day 96 - Custom API Website
Day 97 - An Online Shop
Day 98 - Custom Automation
Day 99 - Analylze and Visualize the Space Race
Day 100 - Analyze Dealths involving Police in the United States


1. Yes, I copied over the directory of 'Day 22' that wass Build Pong: The Famous Arade Game
2. Cleaned up README.md and main.py to "bare bones"
3. Setup virtual environment...

    python -m venv venv
    source venv/bin/activate
    python -m pip install --upgrade pip    

4. Renamed 168.py to main.py and tried to run it, but got some errors... (see #1 in Research & Planning)

5. 



### TBD, Research & Planning 

1. When back to 'Day 22 - Build Pong: The Famous Arcade Game'
    a. Copied over my old code ☑️
    b. Checked to see if it would run ☑️
        - Setup virtual enviroment (and copied over .gitignore from Day 94)
        - Renamed 168.py to main.py
        - Tried to run, but got error
        - Somehow my Python was defaulting back to the default, so had to update environment for Homebrew install 
        - Had to clean up Python and modules (and to fix)
        - Yeah, finally ran but wonkey...but real go was to understand code
        - Real meat was with Classes inside pong.py
        - Each item in game is an instance of Turlle class that define it, will this will likely define each 
            - invader
            - blockades
            - guns
            - laser
            
    c. Reviewed the example at https://elgoog.im/space-invaders/

    d. Studied the Wikipedia page at https://en.wikipedia.org/wiki/Space_Invaders

    e. Drafted an approach 


         
        





### TBD, Development Work

### TBD, Wrapping Up 

1. Documentation (updating README.md) - 

2. Revision Control (updating Git Hub) - 

    Update requirements.txt →

        source venv/bin/activate
        pip freeze > requirements.txt

    Push to Git Hub (with naming convention) →

        git status
        git add .
        git commit -m "Day 95 - Space Invaders Game completed"
        git push origin main
        git tag -a day95 -m "Space Invaders Game completed"
        git push origin day95




5.  Lesson -

    Overview - This project was interesting because the baseline Python development was the easy part. The goal was to automate Google's Dinosaur Game by identifying the dinosaur on the screen, detecting approaching obstacles, and simulating keyboard input to make the dinosaur jump. The specific requirement was to use PyAutoGUI and Pillow for image recognition, pixel analysis, and timing logic. The real challenge was not writing the Python code but getting the different components (one being my development laptop) to work together consistently. What initially seemed like a relatively straightforward automation project turned into another rabbit hole involving screenshot performance, detection thresholds, screen coordinates, and debugging. Even with help from my “favorite” LLM, I spent days troubleshooting, determined to make it work.  Then something clicked that this was a class project, not a “real-world” product.

    Product - Well, I have something that partially works. It jumps over the first obstacle but crashes into the second. Again, this is more of a prototype than a fully vetted product.

    Code - The source code is available at: https://github.com/remonhi/Automate-the-Google-Dinosaur-Game-Day-94-. The implementation uses Python, PyAutoGUI, and Pillow for screen recognition, image processing, obstacle detection, and simulated keyboard input. The project also incorporates multiscale image matching, configurable detection thresholds, and screenshot-based debugging.

    Going Forward - 

    First, as I think about using Turtle
    Second, again planning a daily
    3rd, only using LLM to consult 



    Lesson Learned - The biggest lesson for me was understanding the difference between solving a problem and continuously optimizing a solution. I spent considerable time adjusting detection regions, thresholds, screenshot methods, and timing parameters in pursuit of consistent performance. Some experiments improved the results, while others introduced additional complications. At one point, I found myself moving between PyAutoGUI, Pillow, OpenCV, and MSS, adding complexity to a project that had already demonstrated much of its intended functionality.  Second, I learned the basics of using PyAutoGUI and Pillow. I might have a use for these tools in the future, although I wonder whether other Python libraries might be better suited to similar requirements. Finally, I was reminded that debugging is not always about finding another line of code to change. Sometimes the limitations involve execution speed, system behavior, or the tools being used. Understanding those limitations is just as valuable as writing the application itself.  In other words, PATIENCE & PERSISTENCE!

  


6.  Future -

    a. With next 'Portfolio Website' project...
        i. First come up with a 'short_footer.html' to import 
        ii. Copy the deployment steps from 'Day 92' (just start with entire pull from GitHub)

    b. Address how to make site require logins
    
    c. Evaluate how to decide what each users has access to from site.

    d. Perhaps even have a different number of menu items for each user (much much later)

