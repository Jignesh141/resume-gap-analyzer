import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Plus, MessageSquare, Trash2, Edit3, Zap, CheckCircle2, Circle } from 'lucide-react'
import { ActionItem } from '@/types'

interface ActionPlanProps {
  actionItems: ActionItem[]
}

function getActionIcon(actionType: string) {
  switch (actionType) {
    case 'ADD':
      return <Plus className="w-4 h-4" />
    case 'EMPHASIZE':
      return <Zap className="w-4 h-4" />
    case 'REMOVE':
      return <Trash2 className="w-4 h-4" />
    case 'REWORD':
      return <Edit3 className="w-4 h-4" />
    default:
      return <MessageSquare className="w-4 h-4" />
  }
}

function getActionColor(
  actionType: string
): 'default' | 'secondary' | 'destructive' | 'outline' {
  switch (actionType) {
    case 'ADD':
      return 'secondary'
    case 'EMPHASIZE':
      return 'default'
    case 'REMOVE':
      return 'destructive'
    case 'REWORD':
      return 'outline'
    default:
      return 'default'
  }
}

function getPriorityColor(priority: string): string {
  switch (priority) {
    case 'HIGH':
      return 'bg-red-500/20 border-red-500/30 text-red-400'
    case 'MEDIUM':
      return 'bg-yellow-500/20 border-yellow-500/30 text-yellow-400'
    case 'LOW':
      return 'bg-blue-500/20 border-blue-500/30 text-blue-400'
    default:
      return 'bg-slate-500/20 border-slate-500/30 text-slate-400'
  }
}

export function ActionPlan({ actionItems }: ActionPlanProps) {
  const [completedItems, setCompletedItems] = useState<string[]>([])

  const toggleComplete = (id: string) => {
    setCompletedItems((prev) =>
      prev.includes(id) ? prev.filter((item) => item !== id) : [...prev, id]
    )
  }

  const groupedItems = {
    HIGH: actionItems.filter((item) => item.priority === 'HIGH'),
    MEDIUM: actionItems.filter((item) => item.priority === 'MEDIUM'),
    LOW: actionItems.filter((item) => item.priority === 'LOW'),
  }

  const container = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: {
        staggerChildren: 0.05,
      },
    },
  }

  const item = {
    hidden: { opacity: 0, y: 10 },
    show: { opacity: 1, y: 0 },
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Action Plan</CardTitle>
        <CardDescription>
          Prioritized steps to improve your resume match
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-6">
        {['HIGH', 'MEDIUM', 'LOW'].map((priority) => {
          const items = groupedItems[priority as keyof typeof groupedItems]
          if (items.length === 0) return null

          return (
            <div key={priority}>
              <div className="flex items-center gap-2 mb-3">
                <h3 className="font-semibold text-sm">{priority} Priority</h3>
                <span className={`px-2 py-1 rounded text-xs font-medium ${getPriorityColor(priority)}`}>
                  {items.length} items
                </span>
              </div>

              <motion.div
                variants={container}
                initial="hidden"
                animate="show"
                className="space-y-2"
              >
                <AnimatePresence>
                  {items.map((action) => (
                    <motion.div
                      key={action.id}
                      variants={item}
                      exit={{ opacity: 0, x: -20 }}
                      className={`p-4 rounded-lg border transition-all cursor-pointer ${
                        completedItems.includes(action.id)
                          ? 'bg-muted/50 border-border opacity-60'
                          : 'bg-muted/30 border-border hover:border-primary/50 hover:bg-muted/50'
                      }`}
                      onClick={() => toggleComplete(action.id)}
                    >
                      <div className="flex gap-3">
                        <button className="mt-0.5 flex-shrink-0">
                          {completedItems.includes(action.id) ? (
                            <CheckCircle2 className="w-5 h-5 text-green-500" />
                          ) : (
                            <Circle className="w-5 h-5 text-muted-foreground" />
                          )}
                        </button>

                        <div className="flex-1 min-w-0">
                          <div className="flex items-start justify-between gap-2 mb-1">
                            <h4
                              className={`font-semibold text-sm ${
                                completedItems.includes(action.id)
                                  ? 'line-through text-muted-foreground'
                                  : 'text-foreground'
                              }`}
                            >
                              {action.title}
                            </h4>
                            <Badge
                              variant={getActionColor(action.actionType)}
                              className="text-xs flex-shrink-0 gap-1"
                            >
                              {getActionIcon(action.actionType)}
                              {action.actionType}
                            </Badge>
                          </div>

                          <p className="text-xs text-muted-foreground mb-2">
                            {action.description}
                          </p>

                          <div className="flex items-center justify-between">
                            <div className="h-1.5 bg-muted rounded-full flex-1 mr-2 max-w-xs">
                              <motion.div
                                className="h-full bg-gradient-to-r from-blue-500 to-purple-500 rounded-full"
                                initial={{ width: 0 }}
                                animate={{ width: `${action.estimatedImpact}%` }}
                                transition={{ delay: 0.3, duration: 0.8 }}
                              />
                            </div>
                            <span className="text-xs text-muted-foreground font-medium">
                              +{Math.round(action.estimatedImpact)}% impact
                            </span>
                          </div>
                        </div>
                      </div>
                    </motion.div>
                  ))}
                </AnimatePresence>
              </motion.div>
            </div>
          )
        })}

        {/* Summary */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.5 }}
          className="p-4 rounded-lg bg-primary/10 border border-primary/30 mt-6"
        >
          <p className="text-sm font-semibold text-primary mb-1">
            Completion Progress
          </p>
          <div className="w-full h-2 bg-primary/20 rounded-full overflow-hidden">
            <motion.div
              className="h-full bg-gradient-to-r from-blue-500 to-purple-500"
              initial={{ width: 0 }}
              animate={{
                width: `${actionItems.length > 0 ? (completedItems.length / actionItems.length) * 100 : 0}%`,
              }}
              transition={{ duration: 0.5 }}
            />
          </div>
          <p className="text-xs text-muted-foreground mt-2">
            {completedItems.length} of {actionItems.length} actions completed
          </p>
        </motion.div>
      </CardContent>
    </Card>
  )
}
