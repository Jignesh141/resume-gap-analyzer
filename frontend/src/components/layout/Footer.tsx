import { motion } from 'framer-motion'

export function Footer() {
  return (
    <footer className="border-t border-border/40 bg-muted/50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <motion.div
          className="text-center text-sm text-muted-foreground"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
        >
          <p>
            Resume Gap Analyzer © 2024. Built with precision to land your dream job.
          </p>
        </motion.div>
      </div>
    </footer>
  )
}
