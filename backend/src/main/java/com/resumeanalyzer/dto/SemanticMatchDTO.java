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
public class SemanticMatchDTO {

    @JsonProperty("resume_term")
    private String resumeTerm;

    @JsonProperty("jd_term")
    private String jdTerm;

    @JsonProperty("similarity_score")
    private Double similarityScore;

    private String explanation;
}
