# AI Usage in Website Development

## Project Overview
This document outlines how I leveraged various AI tools to develop and debug my personal portfolio website, highlighting the challenges faced and solutions discovered along the way.

## Initial Development Phase

### ChatGPT + VS Code Attempt
I initially started this project using **ChatGPT** for code generation and **VS Code** as my development environment. This combination worked well for:
- Generating initial Flask application structure
- Creating basic HTML templates
- Setting up the database schema
- Writing initial CSS styling

However, I encountered a significant roadblock when trying to connect the SQLite database to the projects HTML page. Despite multiple attempts and iterations with ChatGPT, I struggled to:
- Properly map database column names to the application code
- Debug the SQLite connection issues
- Resolve the image file extension mismatches
- Understand the relationship between the DAL (Data Access Layer) and the Flask routes

The debugging process became increasingly frustrating as I couldn't get the projects page to display data from the database, even though the database contained the correct information.

## The Cursor Breakthrough

### Why I Switched to Cursor
After several days of struggling with the database connection issues, I decided to try **Cursor**, an AI-powered code editor. This proved to be a game-changer for several reasons:

1. **Contextual Understanding**: Cursor could analyze my entire codebase and understand the relationships between files
2. **Real-time Debugging**: The AI could identify specific issues by examining the actual database structure and comparing it with the code
3. **Comprehensive Problem Solving**: Instead of piecemeal fixes, Cursor provided complete solutions that addressed multiple related issues simultaneously

### Key Issues Resolved with Cursor

#### Database Column Name Mismatch
- **Problem**: Database had columns named `Title`, `Description`, `ImageFileName` (capitalized) but code expected lowercase versions
- **Solution**: Cursor identified this immediately and updated all SQL queries to use proper column aliases

#### Image File Extension Issues
- **Problem**: Database referenced `.jpg` files but actual images were `.png`
- **Solution**: Cursor updated the database records to match the actual file extensions

#### Database ID Column Problems
- **Problem**: Code was looking for an `id` column that didn't exist
- **Solution**: Updated queries to use SQLite's built-in `rowid` instead

## Development Process with AI

### Iterative Problem Solving
The AI-assisted development process involved:
1. **Code Analysis**: AI examined the entire codebase to understand the architecture
2. **Database Inspection**: AI checked the actual database structure and content
3. **Issue Identification**: AI pinpointed specific mismatches between code and data
4. **Solution Implementation**: AI provided targeted fixes for each identified problem
5. **Testing**: AI helped verify that solutions worked correctly

### Form Enhancement
After fixing the core functionality, I used AI to completely redesign the project submission form:
- **Modern UI/UX**: Created a professional, responsive form design
- **User Experience**: Added real-time validation, character counters, and helpful hints
- **Visual Polish**: Implemented gradient backgrounds, smooth animations, and mobile responsiveness

## Key Learnings

### AI Tool Selection Matters
- **ChatGPT**: Excellent for initial code generation and general programming concepts
- **Cursor**: Superior for debugging complex issues and understanding codebase relationships
- **Context is Critical**: Having AI that can see and understand your entire project makes a huge difference

### Debugging Strategy
1. **Start with the data**: Always check what's actually in your database
2. **Trace the flow**: Follow data from database → DAL → routes → templates
3. **Look for mismatches**: Column names, data types, and file paths are common culprits
4. **Test incrementally**: Fix one issue at a time and verify each fix works

### AI-Assisted Development Benefits
- **Faster Problem Resolution**: What took days with traditional debugging was solved in minutes
- **Comprehensive Solutions**: AI identified and fixed multiple related issues simultaneously
- **Learning Opportunity**: Each fix came with explanations that helped me understand the underlying problems
- **Code Quality**: AI suggestions often included best practices and modern coding patterns

## Final Results

The website now works perfectly with:
- ✅ **Functional Projects Page**: Displays all projects from the database with correct images
- ✅ **Professional Add Project Form**: Modern, user-friendly interface with validation
- ✅ **Responsive Design**: Works seamlessly on desktop and mobile devices
- ✅ **Clean Code**: Well-structured, maintainable codebase

## Conclusion

This project demonstrated the power of AI-assisted development, particularly when dealing with complex debugging scenarios. While ChatGPT was valuable for initial development, Cursor's ability to understand and analyze the entire codebase proved essential for resolving the database connection issues. The combination of both tools, used at different stages of development, created an efficient and effective workflow that resulted in a fully functional, professional website.

The key takeaway is that different AI tools excel at different tasks, and knowing when to switch tools can make the difference between hours of frustration and quick, successful problem resolution.
