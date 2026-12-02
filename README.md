# PDF Word Focus Reader (Velocity)

A minimal, powerful Speed Reading application based on the Rapid Serial Visual Presentation (RSVP) method.

-> Features

-   Focus Reading: Displays one word at a time centered on the "Optimal Recognition Point" (ORP).
-   Pivot Highlighting: The pivot letter is white, while the rest of the word is red, guiding your eye to the center.
-   PDF Support: Extracts text directly from standard PDF files.
-   Visual Selection: View the original PDF page and click anywhere to instantly start reading from that exact spot.
-   Adjustable Speed: Control WPM (Words Per Minute) from 60 to 1000.
-   Navigation: Skip straight to specific pages (perfect for skipping intros/contents).

-> How to Use

1.  Run the application (see below).
2.  Click Open PDF and select a file.
3.  Use the Page input to jump to Chapter 1 if needed.
4.  OR Click "Visual Select" to see the PDF page and click on a specific sentence to start there.
5.  Adjust Speed slider to find your comfortable pace.
6.  Click Play (or press Spacebar if focused).

-> Running the App

1.  Ensure you have Python installed.
2.  Run the script:
    ```
    python start.py
    ```
3.  The app will open in your default browser at `http://localhost:<port>`.

-> Building the Executable (Optional)

If you want to create a standalone `.exe` file:
1.  Install PyInstaller: `pip install pyinstaller`
2.  Run the build command:
    ```
    python -m PyInstaller --onefile --noconsole --name "Velocity" --add-data "index.html;." --clean start.py
    ```
3.  The executable will be created in the `dist/` folder.

-> Technology Stack

-   Frontend: HTML5, CSS3 (Flexbox), Vanilla JavaScript.
-   PDF Processing: [PDF.js](https://mozilla.github.io/pdf.js/) (Client-side extraction).
-   Backend: Python (Simple HTTP Server).
