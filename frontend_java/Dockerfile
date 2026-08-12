ARG JAVA_VERSION=21
FROM eclipse-temurin:${JAVA_VERSION}-jdk AS build
WORKDIR /src
COPY src ./src
RUN javac --release ${JAVA_VERSION} -d out src/main/java/com/example/supplychaintelematics/resource/DomainResource.java
FROM eclipse-temurin:${JAVA_VERSION}-jre
WORKDIR /app
COPY --from=build /src/out ./out
EXPOSE 3000
CMD ["java","-cp","out","com.example.supplychaintelematics.resource.DomainResource"]
