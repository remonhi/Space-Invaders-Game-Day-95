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


    1. Yes, I copied over the directory of 'Day 22' that wass Build Pong: The Famous Arade Game ✅

    2. Cleaned up README.md and main.py to "bare bones" ✅

    3. Setup virtual environment...

        python -m venv venv
        source venv/bin/activate
        python -m pip install --upgrade pip    

    4. Renamed 168.py to main.py and tried to run it, but got some errors... (see #1 in Research & Planning) ✅

    5. Setup Git Hub, https://github.com/remonhi/Space-Invaders-Game-Day-95 ✅

### 12/19/26-12/20/26, Research & Planning 📚

1. When back to 'Day 22 - Build Pong: The Famous Arcade Game' ✅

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

2. Reviewed the example at https://elgoog.im/space-invaders/ - Oh, I am really excited about setting this run on a web brower; however, trying to hold myself back to just protype this.  I would love to have a full blown version of some type of video game on my 'Portfolio Website.' ☑️

3. Studied the Wikipedia page at https://en.wikipedia.org/wiki/Space_Invaders - It is interesting that in early days of video games that "designers" had to enngineer the hardware.  However, reading this help with starting to think again about the "objectes" that woudl be...

        - Laser
        - Invader
        - Bunker

        ...and yeah it took the original designer approxmately a year to develop it with Assembly Language for the Intel 8080 platform. 

4. Drafted an approach - 

        Okay, enough of that rabbit hole for now.  I would love to build a full blown and web-based version of Space Invaders that would be part of my ‘Portfolio Website’ yet just don’t have the time for all that right now.  Plus, games and graphics is not my top interest.  So, I think the goal is to stick a “prototype” to complete the class assignment, and evaluate lessons learned, and skills that can be ported to my future development project.  From here, I am thinking the approach is…

            1.	Setup Turtle environment that includes the game play area.
            2.	Create the objects for an Invader, Cannon, Bunker and Score.
            3.	Figure out how to make a single Invader move and shoot
            4.	Figure out how to make Cannon move and shot
            5.	Figure how to have Bunder take a shot, but then deteriorate 
            6.	Address how to determine of a hit to an Invader
            7.	Address how to determine a hit to the Cannon
            8.	Keep score and lives count

        After "consulting", came up with the outline in 'Development Work' section that is a M.V.P. - Minimum Viable Prototype.  
    
### 12/20/26-12/22/26, Development Work

1. Establish the Foundation ✅

    a. Configure the Game Environment ☑️
        - Create the Turtle screen. ✔
        - Define the game window dimensions.✔
        - Configure the background and boundaries.✔
        - Establish screen refresh behavior.✔

    b. Create the Game Objects ☑️
        - Create an `Invader` class. ✔
        - Create a `Cannon` class. ✔
        - Create a `Bunker` class. ✔
        - Create a `Projectile` class. ✔
        - Create a `Scoreboard` class. ✔

    c. Implement Invader Movement ☑️
        - Display a single invader.✔
        - Move the invader horizontally. ✔
        - Reverse direction when reaching a boundary. ✔
        - Update to the WIDTH and HEIGHT constants ✔
        - Move the invader downward when changing direction.✔

    d. Implement Cannon Movement ☑️
        - Display the cannon near the bottom of the screen.✔
        - Implement left and right keyboard controls. ✔
        - Prevent the cannon from moving beyond the game boundaries. ✔

    e. Create more Baricades ☑️
        - Make 2 more (and don't plan for anymore) ✔
        - Think about changing color, but don't put in logic yet. ❌

2. Implement Gameplay ✅

   a. Implement Cannon Shooting ☑️
        - Use the Space key to fire. ✔
        - Create an upward-moving projectile.✔
        - Remove projectiles that leave the screen. ✔
        - 

   b. Implement Invader Shooting ☑️
        - Allow the invader to fire downward.✔
        - Introduce a simple firing interval.✔
        - Remove projectiles that leave the screen.✔

   c. Detect Invader Hits ☑️
        - Detect collisions between cannon projectiles and invaders.✔
        - Remove an invader when hit.✔ 
        - Update the player's score. ✔

   d. Detect Cannon Hits ☑️
        - Detect collisions between invader projectiles and the cannon. ✔
        - Reduce the player's remaining lives.✔
        - Update the scoreboard.✔

   e. Implement Bunker Damage ☑️
            - Validate removal of pong.py library ✔
            - Clean up variable and method names ✔
            - Create 3 barriers with a "list" ✔
            - Setup value and colors for damage (instead of pixels) ✔
            - Create values and methods to "take the hit" (from both sides) and change color (or remove) ✔
            - Destry barrier if colides with an invader ✔
                       
3. Complete the Minimum Viable Prototype ✅

   a. Create an invader formation - tag 'formation' ☑️
        i. Yes, create list of invaders ✔
        ii. Figure out how t make them all move together ✔
        iii. Hmmm, make them all change direction together ✔
        iv. Collision with barricade ✔
        v. Collision with cannon ❌
        vi. Position overrun ✔
        vii.  Updated shooting of lasers for the array. ✔

   b. Implement Game Over, Reset, Quit, etc. ☑️
    - When something happens, display just under the scoreboard -
        - Invader Hit ✔
        - Cannon Hit ✔
        - Lost Barricade ✔
        - Cannons Destroyed ✔
            - Issue with losing life
            - Issue with barricade working
        - Formation Destroyed ✔
        - Setup gamerunning status ✔

    c. Test all end game conditions  ☑️
        1. Lives Lost - Stop moving the formation ✔
        2. Position Overrun - Stop moving the formation ✔
        3. Invastion Stopped - All invaders killed and permanent status update ✔
        4. Restart Game - Allow the player to restart the game after lost lives, overrun, or victory ✔
        5. Quit Game - Setup option to quit game at any time ✔

   d. Cleaning up the code ☑️
        - Look for ! TESTING NOW WITH UNLIMITED LIVES, BUT NEED TO CHANGE LATER ✔
        - Clean up comments ✔
        - Note out of scope making this perfectly like the game ✔
        - "Code Review" with copilot ✔
        
### 12/22/26, Wrapping Up ✅

1. Documentation (updating README.md) - 

2. Revision Control (updating requirements.txt Git Hub) -

3.  Lesson -

Overview - Well, working with Python's Turtle module has been a **grind** for me. Overall, I do not have much interest in desktop graphics development. However, I appreciate the opportunity this project provided to explore object-oriented programming (OOP) more deeply. After researching the origins of Space Invaders, I also gained a greater appreciation for modern development tools. I am certainly glad I did not have to build the hardware and then program the game in Assembly language! The most interesting aspect of this project was making the different game objects interact with one another. I also enjoyed learning how to establish a game loop using `screen.mainloop()` and a separate function to coordinate what happens during each update. As the pieces started working together, the entire process began to feel like a tennis match, with events and responses going back and forth.

Product - Yes, I had to resist going down too many rabbit holes on this project, but I still managed to explore a few! I first  developed a working prototype with a single invader; however, once that was functioning, I could not resist expanding the game to include multiple invaders moving together in formation. I organized the invaders into a list (similar to an array) to manage them collectively. This introduced additional challenges involving movement, collision detection, and coordinating the behavior of multiple objects. I encountered a few obstacles along the way, which required additional research, debugging, and consultation. Ultimately, I was able to bring the different components together into a functioning game.

Code - The source code is available on GitHub → https://github.com/remonhi/Space-Invaders-Game-Day-95.  The implementation uses Python's Turtle module, with object-oriented programming to manage the game's components and interactions.

Going Forward -

    1. Explore OOP best practices
    2. Maintain a daily coding routine
    3. Use LLMs primarily for consultation

Lessons Learned - This project gave me an opportunity to become more familiar with OOP. I created separate classes for the game's components, allowing each object to manage its own attributes and behavior. I also reinforced my understanding of Python lists, iteration, and managing collections of objects. One particularly useful discovery was the `zip()` function, which helped me associate individual invaders with their corresponding laser objects. Another important lesson was understanding event-driven programming and game-state management. Using `screen.mainloop()` alongside scheduled updates helped me understand how a game continuously responds to events without relying on a traditional `while` loop. I also discovered just how involved game development can become. Managing movement, collisions, scoring, lives, victory conditions, and restarting requires careful coordination between multiple objects and states. This made me wonder how similar principles might apply to programming drones, robots, and other systems that must continuously monitor conditions and respond to changing environments. Although I may find another use for Turtle in the future, I am curious about exploring alternative libraries and frameworks for graphics and game development. My biggest takeaway is that desktop graphics may not be my preferred area of development, this project reinforced the value of OOP, event-driven programming, and understanding how independent components work together to create a functioning system. 
  
4.  Future -

    a. With next 'Portfolio Website' project...
        i. First come up with a 'short_footer.html' to import 
        ii. Copy the deployment steps from 'Day 92' (just start with entire pull from GitHub)

    b. Address how to make site require logins
        i. Start with information from this post, https://www.facebook.com/share/r/1JToL2MumF/
    
    c. Evaluate how to decide what each users has access to from site.

    d. Perhaps even have a different number of menu items for each user (much much later).

    e. Enable Uncode highting in VSCode.

    f. Find application to track my "keyboard time" for development. .



