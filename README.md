# Citizen Reporting Tool

## Overview
Citizen Tool 2 is a web-based application designed to streamline issue reporting and resolution for citizens. The platform allows users to report issues, track their status, and interact with volunteers and authorities for resolution. It includes dashboards for administrators, authorities, and volunteers to manage and monitor issues effectively.

## Features
- **User Management**: Signup, login, and role-based access for citizens, volunteers, and administrators.
- **Issue Reporting**: Citizens can report issues with descriptions and images.
- **Dashboards**:
  - Admin Dashboard: Manage users, monitor issues, and oversee platform activity.
  - Authority Dashboard: View and resolve issues assigned to authorities.
  - Volunteer Dashboard: Track and assist with issues assigned to volunteers.
- **Issue Tracking**: Real-time updates on issue status, including verification and resolution.
- **Media Management**: Upload and manage images for reported issues and resolutions.
- **Responsive Design**: Optimized for both desktop and mobile devices.

## Project Structure
- **accounts/**: Handles user authentication, forms, and user-related utilities.
- **citizentool/**: Core project settings and configurations.
- **core/**: Contains shared models and utilities used across the application.
- **dashboard/**: Manages dashboards for different user roles.
- **issues/**: Handles issue reporting, tracking, and resolution.
- **templates/**: HTML templates for the frontend.
- **static/**: Static files like CSS and images.
- **media/**: Stores uploaded images for issues and resolutions.

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd Citizen Tool 2 Project
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage
1. Open the application in your browser at `http://127.0.0.1:8000/`.
2. Create an account or log in with an existing account.
3. Use the appropriate dashboard based on your role:
   - Admin: Manage users and monitor issues.
   - Authority: Resolve issues assigned to you.
   - Volunteer: Assist with issues assigned to you.
4. Citizens can report issues and track their status.

## Technologies Used
- **Backend**: Django
- **Frontend**: HTML, CSS
- **Database**: SQLite (default, can be replaced with PostgreSQL/MySQL)
- **Other**: Django Admin for backend management

## Contributing
1. Fork the repository.
2. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Commit your changes:
   ```bash
   git commit -m "Add your message"
   ```
4. Push to the branch:
   ```bash
   git push origin feature/your-feature-name
   ```
5. Open a pull request.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contact
For any inquiries or support, please contact the project maintainer at [your-email@example.com].