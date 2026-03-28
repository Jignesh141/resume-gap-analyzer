import { useState } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, X } from 'lucide-react'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Textarea } from '@/components/ui/textarea'
import { Button } from '@/components/ui/button'

interface ResumeUploadProps {
  onFileSelect: (file: File) => void
  onTextSelect: (text: string) => void
  selectedFile?: File
  selectedText: string
}

export function ResumeUpload({
  onFileSelect,
  onTextSelect,
  selectedFile,
  selectedText,
}: ResumeUploadProps) {
  const [uploadedFileName, setUploadedFileName] = useState<string | null>(null)

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop: (acceptedFiles) => {
      if (acceptedFiles.length > 0) {
        const file = acceptedFiles[0]
        const validTypes = [
          'application/pdf',
          'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
          'application/msword',
        ]

        if (validTypes.includes(file.type)) {
          onFileSelect(file)
          setUploadedFileName(file.name)
        }
      }
    },
    accept: {
      'application/pdf': ['.pdf'],
      'application/msword': ['.doc'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': [
        '.docx',
      ],
    },
  })

  const clearFile = () => {
    setUploadedFileName(null)
    onFileSelect(null as any)
  }

  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle>Resume</CardTitle>
        <CardDescription>Upload or paste your resume content</CardDescription>
      </CardHeader>
      <CardContent>
        <Tabs defaultValue="upload" className="w-full">
          <TabsList className="grid w-full grid-cols-2">
            <TabsTrigger value="upload">Upload File</TabsTrigger>
            <TabsTrigger value="paste">Paste Text</TabsTrigger>
          </TabsList>

          <TabsContent value="upload" className="space-y-4">
            {!uploadedFileName ? (
              <motion.div
                {...getRootProps()}
                className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-all ${
                  isDragActive
                    ? 'border-primary bg-primary/10 scale-105'
                    : 'border-border hover:border-primary/50'
                }`}
                animate={{
                  scale: isDragActive ? 1.02 : 1,
                }}
              >
                <input {...getInputProps()} />
                <motion.div
                  initial={{ scale: 0 }}
                  animate={{ scale: 1 }}
                  transition={{ type: 'spring', stiffness: 100 }}
                >
                  <Upload className="w-12 h-12 mx-auto mb-2 text-primary opacity-80" />
                </motion.div>
                <p className="font-semibold text-foreground mb-1">
                  Drop your resume here
                </p>
                <p className="text-sm text-muted-foreground">
                  or click to browse (PDF, DOCX, DOC)
                </p>
              </motion.div>
            ) : (
              <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="bg-muted/50 border border-border rounded-lg p-4 flex items-center justify-between"
              >
                <div className="flex items-center gap-3">
                  <div className="p-2 rounded bg-primary/20">
                    <FileText className="w-5 h-5 text-primary" />
                  </div>
                  <div>
                    <p className="font-semibold text-sm">{uploadedFileName}</p>
                    <p className="text-xs text-muted-foreground">
                      Ready for analysis
                    </p>
                  </div>
                </div>
                <Button
                  variant="ghost"
                  size="icon"
                  onClick={clearFile}
                  className="text-destructive hover:bg-destructive/20"
                >
                  <X className="w-4 h-4" />
                </Button>
              </motion.div>
            )}
          </TabsContent>

          <TabsContent value="paste" className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">
                Paste your resume text
              </label>
              <Textarea
                placeholder="Paste your complete resume here. Include your skills, experience, education, and any other relevant information..."
                value={selectedText}
                onChange={(e) => onTextSelect(e.target.value)}
                className="min-h-[300px] font-mono text-xs"
              />
              <div className="flex justify-between items-center">
                <p className="text-xs text-muted-foreground">
                  {selectedText.length} characters
                </p>
                {selectedText.length > 50 && (
                  <motion.p
                    initial={{ opacity: 0 }}
                    animate={{ opacity: 1 }}
                    className="text-xs text-green-500"
                  >
                    Ready to analyze
                  </motion.p>
                )}
              </div>
            </div>
          </TabsContent>
        </Tabs>
      </CardContent>
    </Card>
  )
}
