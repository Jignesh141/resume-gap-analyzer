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
public class ActionItemDTO {

    private String priority;

    private String category;

    private String action;

    private String details;

    @JsonProperty("estimated_impact")
    private String estimatedImpact;
}
