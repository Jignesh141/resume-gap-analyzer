import { CardContent, Card, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Textarea } from '@/components/ui/textarea'
import { motion } from 'framer-motion'

interface JobDescriptionInputProps {
  value: string
  onChange: (value: string) => void
}

const EXAMPLE_JD = `Senior Full Stack Engineer

We are looking for an experienced Full Stack Engineer with 5+ years of experience.

Key Responsibilities:
- Design and implement scalable APIs using Node.js/Java
- Develop responsive frontend applications with React
- Collaborate with product and design teams
- Mentor junior developers
- Participate in code reviews

Required Skills:
- 5+ years of software development experience
- Strong knowledge of JavaScript/TypeScript
- React, Node.js, or Spring Boot
- SQL and NoSQL databases
- Git and CI/CD pipelines
- System design and architecture

Nice to Have:
- Kubernetes and Docker
- AWS or GCP
- GraphQL
- Microservices architecture

We offer competitive salary, health benefits, and growth opportunities.`

export function JobDescriptionInput({
  value,
  onChange,
}: JobDescriptionInputProps) {
  return (
    <Card className="h-full">
      <CardHeader>
        <CardTitle>Job Description</CardTitle>
        <CardDescription>Paste the job description you're applying for</CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.1 }}
        >
          <Textarea
            placeholder="Paste the complete job description here..."
            value={value}
            onChange={(e) => onChange(e.target.value)}
            className="min-h-[400px] font-mono text-xs"
          />
          <div className="flex justify-between items-center mt-2">
            <p className="text-xs text-muted-foreground">
              {value.length} characters
            </p>
            {value.length > 100 && (
              <motion.p
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                className="text-xs text-green-500"
              >
                Ready to analyze
              </motion.p>
            )}
          </div>
        </motion.div>

        <motion.div
          className="p-4 rounded-lg bg-muted/50 border border-border"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.2 }}
        >
          <p className="text-xs font-semibold text-muted-foreground mb-2">
            Example JD:
          </p>
          <p className="text-xs text-muted-foreground leading-relaxed line-clamp-3">
            {EXAMPLE_JD}
          </p>
          <button
            onClick={() => onChange(EXAMPLE_JD)}
            className="text-xs text-primary hover:underline mt-2"
          >
            Use example →
          </button>
        </motion.div>
      </CardContent>
    </Card>
  )
}
