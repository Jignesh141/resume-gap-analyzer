package com.resumeanalyzer.service;

import com.resumeanalyzer.config.WebClientConfig;
import com.resumeanalyzer.dto.AnalysisResponse;
import com.resumeanalyzer.dto.NlpAnalysisRequest;
import com.resumeanalyzer.exception.NlpServiceException;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.web.reactive.function.client.WebClient;
import org.springframework.web.reactive.function.client.WebClientException;
import reactor.core.publisher.Mono;
import reactor.util.retry.Retry;

import java.time.Duration;

@Slf4j
@Service
public class NlpService {

    private final WebClient nlpWebClient;
    private final WebClientConfig.NlpServiceProperties nlpServiceProperties;

    public NlpService(WebClient nlpWebClient, WebClientConfig.NlpServiceProperties nlpServiceProperties) {
        this.nlpWebClient = nlpWebClient;
        this.nlpServiceProperties = nlpServiceProperties;
    }

    public AnalysisResponse analyzeResume(String resumeText, String jobDescription) {
        NlpAnalysisRequest request = NlpAnalysisRequest.builder()
                .resumeText(resumeText)
                .jobDescription(jobDescription)
                .build();

        log.debug("Sending analysis request to NLP service");

        try {
            return nlpWebClient.post()
                    .uri("/api/v1/analyze")
                    .bodyValue(request)
                    .retrieve()
                    .onStatus(status -> !status.is2xxSuccessful(),
                            clientResponse -> clientResponse.bodyToMono(String.class)
                                    .flatMap(body -> Mono.error(
                                            new NlpServiceException(
                                                    "NLP service returned status " +
                                                            clientResponse.statusCode() +
                                                            ": " + body))))
                    .bodyToMono(AnalysisResponse.class)
                    .retryWhen(Retry.backoff(
                            nlpServiceProperties.getRetryAttempts(),
                            Duration.ofMillis(nlpServiceProperties.getRetryDelayMs()))
                            .maxBackoff(Duration.ofSeconds(10))
                            // Only retry on connection errors, not on NlpServiceException (4xx/5xx from NLP)
                            .filter(throwable -> !(throwable instanceof NlpServiceException))
                            .doBeforeRetry(signal -> log.warn("Retrying NLP service call, attempt: {}",
                                    signal.totalRetries() + 1)))
                    .timeout(Duration.ofSeconds(nlpServiceProperties.getTimeoutSeconds()))
                    .block();
        } catch (WebClientException e) {
            log.error("WebClient error calling NLP service", e);
            throw new NlpServiceException("Failed to connect to NLP service: " + e.getMessage(), e);
        } catch (Exception e) {
            log.error("Error during NLP analysis", e);
            if (e instanceof NlpServiceException) {
                throw (NlpServiceException) e;
            }
            throw new NlpServiceException("NLP analysis failed: " + e.getMessage(), e);
        }
    }
}
