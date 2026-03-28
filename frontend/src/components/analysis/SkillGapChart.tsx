import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts'
import { motion } from 'framer-motion'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { SkillGap } from '@/types'

interface SkillGapChartProps {
  skillGaps: SkillGap[]
}

function getStatusColor(status: string): string {
  switch (status) {
    case 'MATCHED':
      return '#22c55e'
    case 'WEAK':
      return '#eab308'
    case 'MISSING':
      return '#ef4444'
    default:
      return '#6366f1'
  }
}

export function SkillGapChart({ skillGaps }: SkillGapChartProps) {
  const chartData = skillGaps.slice(0, 10).map((gap) => ({
    skill: gap.skill.substring(0, 15),
    match: gap.status === 'MATCHED' ? gap.matchPercentage : 0,
    weak: gap.status === 'WEAK' ? gap.matchPercentage : 0,
    missing: gap.status === 'MISSING' ? 100 : 0,
    fullSkill: gap.skill,
  }))

  const CustomTooltip = ({ active, payload }: any) => {
    if (active && payload && payload.length) {
      const data = payload[0].payload
      return (
        <div className="bg-popover border border-border rounded-lg p-3 shadow-lg">
          <p className="text-xs font-semibold text-foreground">{data.fullSkill}</p>
          <p className="text-xs text-green-400">
            Matched: {Math.round(data.match)}%
          </p>
          <p className="text-xs text-yellow-400">
            Weak: {Math.round(data.weak)}%
          </p>
          <p className="text-xs text-red-400">
            Missing: {Math.round(data.missing)}%
          </p>
        </div>
      )
    }
    return null
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Skill Gap Analysis</CardTitle>
        <CardDescription>Top 10 skills with gap status</CardDescription>
      </CardHeader>
      <CardContent>
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="w-full h-96"
        >
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
              <XAxis
                dataKey="skill"
                tick={{ fontSize: 12, fill: 'rgba(255,255,255,0.7)' }}
                angle={-45}
                textAnchor="end"
                height={100}
              />
              <YAxis tick={{ fontSize: 12, fill: 'rgba(255,255,255,0.7)' }} />
              <Tooltip content={<CustomTooltip />} />
              <Legend
                wrapperStyle={{
                  paddingTop: '20px',
                  fontSize: '12px',
                }}
              />
              <Bar dataKey="match" stackId="a" fill="#22c55e" name="Matched" />
              <Bar dataKey="weak" stackId="a" fill="#eab308" name="Weak" />
              <Bar dataKey="missing" stackId="a" fill="#ef4444" name="Missing" />
            </BarChart>
          </ResponsiveContainer>
        </motion.div>
      </CardContent>
    </Card>
  )
}
