# Quick Start Guide

## Prerequisites

- Node.js 16+ and npm/yarn
- Spring Boot backend running at `http://localhost:8080`

## Setup

1. **Install Dependencies**
   ```bash
   npm install
   ```

2. **Start Development Server**
   ```bash
   npm run dev
   ```
   The app will be available at `http://localhost:5173`

3. **Ensure Backend is Running**
   The Spring Boot backend should be running at `http://localhost:8080` with:
   - `POST /api/analyze` - File upload endpoint
   - `POST /api/analyze-text` - Text input endpoint

## Building for Production

```bash
npm run build
npm run preview
```

## Project Features

### Input Section
- Upload resume as PDF/DOCX or paste text
- Paste job description
- Support for large text inputs with character counts
- Example job description for testing

### Analysis Output
- **Overall Match Score** (0-100) with color-coded feedback
- **Skill Gap Analysis** - Bar chart of matched/weak/missing skills
- **Keyword Analysis** - Green badges for matched, red for missing
- **Semantic Matches** - Similar terms with confidence scores
- **Action Plan** - Prioritized, trackable action items
- **ATS Score** - ATS compatibility metrics and recommendations

### User Experience
- Dark mode by default with toggle
- Smooth animations on all transitions
- Responsive layout for mobile/tablet/desktop
- Loading animation with progress messages
- Error handling with user-friendly messages

## File Structure

```
├── src/
│   ├── components/        # Reusable UI components
│   ├── lib/              # API client and utilities
│   ├── types/            # TypeScript interfaces
│   ├── App.tsx           # Main application
│   └── main.tsx          # Entry point
├── package.json          # Dependencies and scripts
├── vite.config.ts        # Vite configuration with API proxy
├── tailwind.config.js    # Tailwind theming
└── tsconfig.json         # TypeScript configuration
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## API Integration

The frontend connects to the Spring Boot backend via these endpoints:

### POST /api/analyze
Upload a resume file and get analysis.

```javascript
const formData = new FormData()
formData.append('file', resumeFile)
formData.append('jobDescription', jobDescription)

const response = await axios.post('/api/analyze', formData, {
  headers: { 'Content-Type': 'multipart/form-data' }
})
```

### POST /api/analyze-text
Analyze resume text directly.

```javascript
const response = await axios.post('/api/analyze-text', {
  resumeText: resumeContent,
  jobDescription: jobDescription
})
```

## Expected Response Format

```json
{
  "overallMatchScore": 75,
  "skillGaps": [
    {
      "skill": "React",
      "status": "MATCHED",
      "relevanceScore": 0.95,
      "matchPercentage": 100
    }
  ],
  "keywordMatches": [
    {
      "keyword": "JavaScript",
      "matched": true,
      "frequency": 5,
      "priority": "HIGH"
    }
  ],
  "semanticMatches": [
    {
      "resumeTerm": "REST API",
      "jobDescriptionTerm": "RESTful Services",
      "similarityScore": 0.92,
      "explanation": "Both refer to RESTful API development"
    }
  ],
  "actionPlan": [
    {
      "id": "1",
      "title": "Add Docker experience",
      "description": "Highlight Docker containerization skills",
      "priority": "HIGH",
      "actionType": "ADD",
      "estimatedImpact": 15,
      "completed": false
    }
  ],
  "atsMetrics": {
    "overallScore": 82,
    "keywordOptimization": 85,
    "formatting": 80,
    "structureScore": 78,
    "issues": ["Missing key skills"],
    "recommendations": ["Add more technical keywords"]
  },
  "matchedKeywords": ["React", "JavaScript", "TypeScript"],
  "missingKeywords": ["Kubernetes"],
  "weakKeywords": ["Docker"],
  "analysisTimestamp": "2024-01-15T10:30:00Z"
}
```

## Customization

### Theme Colors
Edit `src/index.css` to modify CSS variables for dark/light themes.

### Component Styling
Tailwind CSS utility classes are used throughout. Customize in `tailwind.config.js`.

### API Base URL
Change the proxy target in `vite.config.ts` if backend is on different host/port.

## Troubleshooting

### "Cannot reach backend" error
- Ensure Spring Boot backend is running at `http://localhost:8080`
- Check CORS settings in backend application
- Verify network connectivity

### Build errors
- Clear `node_modules` and run `npm install` again
- Ensure Node.js version is 16+
- Check TypeScript for compilation errors: `npm run build`

### Styles not loading
- Clear browser cache (Ctrl+Shift+Delete or Cmd+Shift+Delete)
- Restart dev server: `npm run dev`

## Browser DevTools

Open DevTools (F12) to:
- Check Network tab for API requests
- View Console for error messages
- Inspect Elements for styling
- Use Performance tab for profiling

## Support

For issues or questions about the frontend:
1. Check this guide
2. Review the code comments
3. Check the backend API response format
