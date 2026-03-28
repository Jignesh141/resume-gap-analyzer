package com.resumeanalyzer.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;
import java.util.Map;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class AnalysisResponse {

    @JsonProperty("overall_match_score")
    private Double overallMatchScore;

    @JsonProperty("skill_gaps")
    private List<SkillGapDTO> skillGaps;

    @JsonProperty("keyword_matches")
    private List<String> keywordMatches;

    @JsonProperty("missing_keywords")
    private List<String> missingKeywords;

    @JsonProperty("semantic_matches")
    private List<SemanticMatchDTO> semanticMatches;

    @JsonProperty("experience_alignment")
    private Map<String, Object> experienceAlignment;

    @JsonProperty("ats_score")
    private Double atsScore;

    @JsonProperty("action_plan")
    private List<ActionItemDTO> actionPlan;
}
