package com.resumeanalyzer.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class SkillGapDTO {

    @JsonProperty("skill_name")
    private String skillName;

    @JsonProperty("gap_type")
    private String gapType;

    private Double confidence;

    private String recommendation;

    private String importance;
}
