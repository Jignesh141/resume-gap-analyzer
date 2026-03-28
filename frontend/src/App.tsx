import { useState, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Header } from '@/components/layout/Header'
import { Footer } from '@/components/layout/Footer'
import { ResumeUpload } from '@/components/upload/ResumeUpload'
import { JobDescriptionInput } from '@/components/upload/JobDescriptionInput'
import { LoadingAnimation } from '@/components/common/LoadingAnimation'
import { AnalysisResults } from '@/components/analysis/AnalysisResults'
import { Button } from '@/components/ui/button'
import { Card } from '@/components/ui/card'
import { analyzeResume, analyzeResumeText } from '@/lib/api'
import { AnalysisResponse } from '@/types'
import { Zap, Sparkles } from 'lucide-react'

export default function App() {
  const [isDark, setIsDark] = useState(true)
  const [resumeFile, setResumeFile] = useState<File | undefined>()
  const [resumeText, setResumeText] = useState('')
  const [jobDescription, setJobDescription] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [analysisResult, setAnalysisResult] = useState<AnalysisResponse | null>(
    null
  )

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }, [isDark])

  const handleAnalyze = async () => {
    if (!jobDescription.trim()) {
      setError('Please enter a job description')
      return
    }

    if (!resumeFile && !resumeText.trim()) {
      setError('Please upload a resume file or paste resume text')
      return
    }

    setLoading(true)
    setError(null)

    try {
      let result: AnalysisResponse

      if (resumeFile) {
        result = await analyzeResume(resumeFile, jobDescription)
      } else {
        result = await analyzeResumeText(resumeText, jobDescription)
      }

      setAnalysisResult(result)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Failed to analyze resume. Please check that the backend is running at http://localhost:8080'
      )
      console.error('Analysis error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setAnalysisResult(null)
    setResumeFile(undefined)
    setResumeText('')
    setJobDescription('')
    setError(null)
  }

  return (
    <div className={isDark ? 'dark' : ''}>
      <div className="min-h-screen bg-background text-foreground flex flex-col">
        <Header isDark={isDark} onToggleDarkMode={() => setIsDark(!isDark)} />

        <main className="flex-1">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <AnimatePresence mode="wait">
              {!analysisResult ? (
                <motion.div
                  key="input"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="space-y-8"
                >
                  {/* Hero Section */}
                  <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.6 }}
                    className="text-center mb-12"
                  >
                    <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary/10 border border-primary/30 mb-4">
                      <Sparkles className="w-4 h-4 text-primary" />
                      <span className="text-xs font-medium text-primary">
                        AI-Powered Resume Analysis
                      </span>
                    </div>
                    <h1 className="text-4xl sm:text-5xl font-bold mb-4 gradient-text">
                      Find Your Perfect Job Match
                    </h1>
                    <p className="text-lg text-muted-foreground max-w-2xl mx-auto">
                      Get instant, actionable insights on how your resume aligns with job
                      descriptions. Optimize your application with AI-powered analysis.
                    </p>
                  </motion.div>

                  {/* Input Section */}
                  <div className="grid lg:grid-cols-2 gap-6">
                    <motion.div
                      initial={{ opacity: 0, x: -20 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ duration: 0.6, delay: 0.1 }}
                    >
                      <ResumeUpload
                        onFileSelect={setResumeFile}
                        onTextSelect={setResumeText}
                        selectedFile={resumeFile}
                        selectedText={resumeText}
                      />
                    </motion.div>

                    <motion.div
                      initial={{ opacity: 0, x: 20 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ duration: 0.6, delay: 0.1 }}
                    >
                      <JobDescriptionInput
                        value={jobDescription}
                        onChange={setJobDescription}
                      />
                    </motion.div>
                  </div>

                  {/* Error Message */}
                  {error && (
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -10 }}
                      className="p-4 rounded-lg bg-red-500/10 border border-red-500/30"
                    >
                      <p className="text-sm text-red-400">{error}</p>
                    </motion.div>
                  )}

                  {/* Analyze Button */}
                  <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.6, delay: 0.2 }}
                    className="flex justify-center"
                  >
                    <Button
                      onClick={handleAnalyze}
                      disabled={
                        loading ||
                        (!resumeFile && !resumeText.trim()) ||
                        !jobDescription.trim()
                      }
                      className="px-8 h-12 text-base font-semibold gap-2 bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 hover:opacity-90 disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                      <Zap className="w-5 h-5" />
                      {loading ? 'Analyzing...' : 'Analyze Resume'}
                    </Button>
                  </motion.div>
                </motion.div>
              ) : (
                <motion.div
                  key="results"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="space-y-8"
                >
                  {/* Results Header */}
                  <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="flex justify-between items-center"
                  >
                    <div>
                      <h2 className="text-3xl font-bold mb-2">Analysis Complete</h2>
                      <p className="text-muted-foreground">
                        Here's how your resume stacks up against this opportunity
                      </p>
                    </div>
                    <Button
                      onClick={handleReset}
                      variant="outline"
                      className="gap-2"
                    >
                      <span>← New Analysis</span>
                    </Button>
                  </motion.div>

                  {/* Results */}
                  <AnalysisResults data={analysisResult} />
                </motion.div>
              )}

              {/* Loading State */}
              {loading && (
                <motion.div
                  key="loading"
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="flex justify-center items-center min-h-[500px]"
                >
                  <LoadingAnimation />
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </main>

        <Footer />
      </div>
    </div>
  )
}
