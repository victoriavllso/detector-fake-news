package com.detector.backend.controller

import com.detector.backend.service.MLIntegrationService
import org.springframework.http.HttpStatus
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import org.springframework.web.server.ResponseStatusException
import reactor.core.publisher.Mono

@RestController
class PredictionController(private val mlIntegrationService: MLIntegrationService) {

    private val letterRegex = Regex("[A-Za-zÀ-ÖØ-öø-ÿ]")
    private val wordRegex = Regex("[A-Za-zÀ-ÖØ-öø-ÿ]{2,}")

    @PostMapping("/predict")
    fun predict(@RequestBody request: Map<String, String>): Mono<*> {
        val rawText = request["text"] ?: ""
        val text = rawText.trim()

        val letterCount = letterRegex.findAll(text).count()
        val wordCount = wordRegex.findAll(text).count()
        val letterRatio = if (text.isEmpty()) 0.0 else letterCount.toDouble() / text.length

        if (text.length < 10 || letterCount < 4 || wordCount < 2 || letterRatio < 0.45) {
            throw ResponseStatusException(
                HttpStatus.BAD_REQUEST,
                "Texto inválido ou sem conteúdo legível para análise."
            )
        }

        return mlIntegrationService.analyzeText(text)
    }
}