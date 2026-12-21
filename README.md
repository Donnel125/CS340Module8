[README.md](https://github.com/user-attachments/files/36631747/README.md)
# CS340Module8# CS 340 – Client/Server Development

**Donnel Mann | Southern New Hampshire University**

## Project Overview

The Grazioso Salvare dashboard is a client/server application designed to help identify potential search-and-rescue training candidates using historical Austin Animal Center shelter data. I developed a MongoDB database interface in Python and connected it to an interactive Dash dashboard. Users can filter dogs by water rescue, mountain or wilderness rescue, and disaster or individual tracking criteria, then explore matching records through a sortable data table, a breed distribution chart, and a geolocation map.

## Portfolio Artifacts

- [ProjectTwoDashboard.ipynb](ProjectTwoDashboard.ipynb) — Final dashboard notebook.
- [CRUD_Python_Module.py](CRUD_Python_Module.py) — Reusable MongoDB database interface.
- [CS340_Project_Two_README.docx](CS340_Project_Two_README.docx) — Project documentation, reproduction instructions, and execution screenshots.
- [Grazioso_Salvare_Logo.png](Grazioso_Salvare_Logo.png) — Client logo required by the dashboard.

### Running the Dashboard

Use the course's compatible Python and JupyterLab environment. Ensure MongoDB is running, the Austin Animal Center dataset has been imported into the `aac.animals` collection, and an authorized `aacuser` account is available. Keep the notebook, CRUD module, and logo in the same directory. Run all notebook cells and open the dashboard URL.

For portfolio security, the notebook now reads the password from the `AAC_MONGODB_PASSWORD` environment variable or prompts for it using `getpass`. This replaces the password-placeholder step described in the original Word README. No actual password should be stored in the notebook or committed to GitHub.

## Project Reflection

### How do I write programs that are maintainable, readable, and adaptable?

I approach maintainability by separating responsibilities, using descriptive names, and writing reusable functions with clear comments. In Project One, I developed the `AnimalShelter` class to handle create, read, update, and delete operations in MongoDB. In Project Two, I reused the class to retrieve the records needed by the dashboard rather than placing database connection and query logic throughout the interface. This separation made it easier to test components independently, troubleshoot connection problems, and modify the dashboard without rewriting the database interface.

The CRUD module also uses input validation and exception handling, and it rejects empty update and delete filters to prevent unintended bulk modifications. In the future, I could adapt this module for inventory management, customer records, or other database-driven applications by parameterizing the database and collection names while retaining the underlying CRUD methods.

### How do I approach a problem as a computer scientist?

I begin by identifying the client's needs and translating them into specific technical requirements. For Grazioso Salvare, I first established the database connection and verified data retrieval. I then translated the rescue profiles into MongoDB queries that matched breed, sex, and age requirements. After confirming the filtering logic, I integrated the table, chart, and map through Dash callbacks. I also considered how missing location values and changes to row selection could affect the user's experience.

Unlike previous courses that focused primarily on individual algorithms or standalone applications, this project required me to coordinate multiple technologies and ensure that data moved correctly between the database, application logic, and browser. In future database projects, I would continue using a requirements-first approach, select appropriate indexes based on common queries, validate data, protect credentials, and test each layer before integrating the full application.

### What do computer scientists do, and why does it matter?

Computer scientists use computational thinking to solve problems and develop systems that help people work more effectively. The Grazioso Salvare project demonstrates how software can transform a large collection of shelter records into useful, accessible information. Instead of manually reviewing thousands of entries, staff can focus on dogs that match a specific rescue profile and examine relevant details and locations through one interface.

The dashboard does not determine whether an animal is actually available or suitable for training; it supports staff in identifying candidates for further evaluation. This project reinforced my understanding that computer science is not simply about writing functional code. It also involves understanding users, protecting information, and designing reliable tools that support informed decisions. These skills will be useful as I continue pursuing software development and cybersecurity.
