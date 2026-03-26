using UnityEngine;

public class CameraOrbit : MonoBehaviour
{
    public Transform target;
    public float distance = 12.0f;
    public float xSpeed = 120.0f;
    public float ySpeed = 120.0f;

    private float x = 0.0f;
    private float y = 0.0f;
    
    // Hackathon specific
    private float autoRotateTimer = 3.0f;
    private bool isAutoRotating = true;

    void Start()
    {
        Vector3 angles = transform.eulerAngles;
        x = angles.y;
        y = angles.x;
        transform.position = new Vector3(0, 8, -distance);
    }

    void LateUpdate()
    {
        if (target)
        {
            if (isAutoRotating)
            {
                x += xSpeed * Time.deltaTime * 0.5f;
                autoRotateTimer -= Time.deltaTime;
                if (autoRotateTimer <= 0) isAutoRotating = false;
            }
            else if (Input.GetMouseButton(0)) // Left click drag
            {
                x += Input.GetAxis("Mouse X") * xSpeed * 0.02f;
                y -= Input.GetAxis("Mouse Y") * ySpeed * 0.02f;
            }

            distance -= Input.GetAxis("Mouse ScrollWheel") * 5;

            Quaternion rotation = Quaternion.Euler(y, x, 0);
            Vector3 position = rotation * new Vector3(0.0f, 0.0f, -distance) + target.position;

            transform.rotation = rotation;
            transform.position = position;
        }
    }
}