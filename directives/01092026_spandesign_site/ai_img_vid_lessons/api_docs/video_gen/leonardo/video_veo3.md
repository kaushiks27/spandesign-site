Veo 3.1
This guide shows how to generate images using Veo 3.1 model via the Leonardo.AI REST API.

This guide shows how to generate images using Veo 3.1 model via the Leonardo.AI REST API.

Sample Request
cURL

curl --request POST \
     --url https://cloud.leonardo.ai/api/rest/v1/generations-image-to-video\
     --header 'accept: application/json' \
     --header 'authorization: Bearer <YOUR_API_KEY>' \
     --header 'content-type: application/json' \
     --data'{
       "prompt": "<YOUR_PROMPT>",
       "imageId" : "<IMAGE_ID_OF_START_FRAME>",
       "imageType": "UPLOADED",
       "endFrameImage":{
           "id" : "<IMAGE_ID_OF_END_FRAME>",
           "type": "UPLOADED"
       },
       "resolution": "RESOLUTION_1080",
       "duration":8,
       "height":1080,
       "width":1920,
       "model": "VEO3_1"
     }'
Recipe
Generate with Veo3.1 1080p Using Text Prompts
Open Recipe
Generate with Veo3.1 Fast 1080p Using Text Prompts
Open Recipe
Generate with Veo3.1 720p 8s Using Start and End Frame
Open Recipe
API Request Endpoint, Headers, Parameters
Endpoint
cURL

https://cloud.leonardo.ai/api/rest/v1/generations-image-to-video
Headers
cURL

--header "accept: application/json" \
--header "authorization: Bearer <YOUR_API_KEY>" \
--header "content-type: application/json"
Body Parameters
Parameter	Type	Definition
duration	number	Specifies the length of the generated video in seconds. Set to 4, 6, or 8.
endFrameImage	object	Defines the ending frame for start-and-end-frame video generation. Must include an image id and type. Only applicable when generating videos using both start and end frames. Requires specifying start frame (imageId, imageType).
height	number	Sets the height of the output video in pixels.
imageId	string	Identifier of the image used as the starting frame for image-to-video generation. The image must exist as an uploaded or previously generated asset.
imageType	string	Specifies the source type of the start frame image. Set to UPLOADED or GENERATED.
isPublic	boolean	Controls whether the generated video is public or private. Set to true to make the generation public, or false to keep it private.
model	string	Selects the Veo model used for generation. Set to VEO3_1, VEO3_1FAST.
prompt	string	Text description that guides the content, style, and motion of the generated video.
resolution	string	Defines the output resolution preset. Set to RESOLUTION_720 and RESOLUTION_1080.
width	number	Sets the width of the output video in pixels.
Default Height and Width
When specifying resolution, please note the following defaults.

Veo3.1 720p generates at an aspect ratio of 16:9 at dimensions 1280x720.

Veo3.1 720p generates at an aspect ratio of 9:16 at dimensions 720x1280.

Veo3.1 1080p generates at an aspect ratio of 16:9 at dimensions 1920x1080.

Veo3.1 1080p generates at an aspect ratio of 9:16 at dimensions 1080x1920.

height and width dimensions specified outside of this will not be accepted.

Please note uploaded images will be cropped to fit those dimensions.

